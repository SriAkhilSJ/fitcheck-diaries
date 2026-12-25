"""Real Affiliate Product Intelligence & Selection Engine (Phase 2).

Builds on `boss_agent.products.CATALOG` (verified 23 Dec 2026 IST) and enforces
strict epistemic honesty:
  * Never invents prices, ratings, reviews, commission rates, stock status,
    or affiliate URLs. Missing values remain explicitly "UNKNOWN" / None.
  * Multi-factor selection (affordability, affiliate readiness, quality
    evidence, versatility, evidence confidence) — NOT highest commission alone.
  * Enforces the public/private boundary: content agents receive a price-free
    creative brief with cloth facts only; prices/links stay private.
  * Emits an owner-assisted ChatGPT Images prompt pack mapped 1:1 to storyboard
    scenes and strictly faceless per Owner Decision OR-008 (Option B).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping

from . import products

BUDGET_CAP_INR = 1499
FACELESS_CAST_BLOCK = (
    "Full-body AI concept Indian male model, mid-20s, mid/average build, neat wavy black hair, "
    "completely smooth blank featureless face (NO eyes, NO nose, NO mouth, smooth matte skin mannequin head)"
)
STUDIO_STYLE_BLOCK = (
    "9:16 vertical 1080x1920 editorial studio photograph, flat warm cream seamless background (#F5EFE1), "
    "soft even diffused studio light, subtle natural floor shadow, photoreal fabric texture, "
    "generous empty space at top center for rule title"
)
NEGATIVE_BLOCK = (
    "no text, no letters, no logos, no brand marks, no watermark, no price tag, "
    "no eyes/nose/mouth, no celebrity likeness, no cropped head, no cropped shoes, no deformed fingers"
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@dataclass(frozen=True)
class ProductCandidate:
    product_id: str
    name: str
    brand: str
    category: str
    merchant: str
    product_url: str = "UNKNOWN"
    price_inr: int | None = None
    mrp_inr: int | None = None
    rating: float | None = None
    fabric_facts: str = "UNKNOWN"
    return_policy: str = "UNKNOWN"
    affiliate_platform: str = "UNKNOWN"
    affiliated: bool | None = None
    social_allowed: bool | None = None
    commission_rate: str = "UNKNOWN"
    availability: str = "UNKNOWN"
    verified_at: str = "UNKNOWN"
    evidence_status: str = "VERIFIED_LOCAL_CATALOG"
    caveats: tuple[str, ...] = field(default_factory=tuple)


def load_verified_candidates() -> list[ProductCandidate]:
    """Load verified candidates from the repository product catalog without inventing missing fields."""
    out: list[ProductCandidate] = []
    for row in products.CATALOG:
        note = str(row.get("note") or "")
        low_note = note.lower()
        merchant = str(row.get("merchant") or "")
        low_merch = merchant.lower()
        brand = str(row.get("name") or "").split()[0]
        if "cuelinks" in low_merch:
            platform = "Cuelinks"
        elif "earnly" in low_merch:
            platform = "Earnly (manual only)"
        else:
            platform = "UNKNOWN"

        affiliated: bool | None
        if "needs affiliated=true" in low_note or "affiliated=true check" in low_note:
            affiliated = None
        elif "affiliated=true" in low_note:
            affiliated = True
        elif "affiliated=false" in low_note:
            affiliated = False
        else:
            affiliated = None

        social_allowed: bool | None
        if "social allowed" in low_merch:
            social_allowed = True
        elif "social=false" in low_note or "social_allowed=false" in low_note:
            social_allowed = False
        else:
            social_allowed = None

        return_policy = "7-day returns" if "7-day returns" in (str(row.get("cloth") or "") + " " + note).lower() else "UNKNOWN"
        caveats: list[str] = []
        if rating := row.get("rating"):
            if float(rating) < 4.0:
                caveats.append(f"mixed rating {rating}/5 — must disclose honestly")
        if affiliated is None:
            caveats.append("affiliate link status unverified (needs affiliated=true check)")
        if "manual" in low_merch:
            caveats.append("manual link creation only (no automation, no paid ads)")
        caveats.append("stock/size availability and commission rate UNKNOWN until live network check")

        out.append(
            ProductCandidate(
                product_id=str(row["id"]),
                name=str(row["name"]),
                brand=brand,
                category=str(row.get("category") or "UNKNOWN"),
                merchant=merchant,
                product_url="UNKNOWN (not stored in local catalog; verify live before linking)",
                price_inr=int(row["price"]) if row.get("price") is not None else None,
                mrp_inr=int(row["mrp"]) if row.get("mrp") is not None else None,
                rating=float(row["rating"]) if row.get("rating") is not None else None,
                fabric_facts=str(row.get("cloth") or "UNKNOWN"),
                return_policy=return_policy,
                affiliate_platform=platform,
                affiliated=affiliated,
                social_allowed=social_allowed,
                commission_rate="UNKNOWN",
                availability="UNKNOWN",
                verified_at=str(row.get("verified") or "UNKNOWN"),
                evidence_status="VERIFIED_LOCAL_CATALOG",
                caveats=tuple(caveats),
            )
        )
    return out


def score_candidate(c: ProductCandidate, *, budget_cap_inr: int = BUDGET_CAP_INR) -> dict[str, Any]:
    """Transparent, multi-factor product evaluation (NOT commission-only)."""
    reasons: list[str] = []
    risks: list[str] = list(c.caveats)

    # 1. Affordability (0-25)
    if c.price_inr is None:
        afford = 0
        risks.append("price UNKNOWN")
    elif c.price_inr <= budget_cap_inr:
        afford = 25 if c.price_inr <= 1000 else 20
        reasons.append(f"under private budget cap (INR {c.price_inr} <= {budget_cap_inr})")
    else:
        afford = 5
        risks.append(f"exceeds private budget cap (INR {c.price_inr} > {budget_cap_inr})")

    # 2. Affiliate readiness (0-30) — NOT highest commission, prioritizes verified eligibility
    aff = 0
    if c.affiliated is True:
        aff += 20
        reasons.append("affiliated=true verified")
    elif c.affiliated is False:
        risks.append("affiliated=false — non-earning")
    else:
        aff += 8
    if c.social_allowed is True:
        aff += 10
        reasons.append("social_media_publishers_allowed=true")
    elif c.social_allowed is False:
        aff = 0
        risks.append("social media NOT allowed — blocked for Instagram")

    # 3. Quality & return evidence (0-20)
    qual = 0
    if c.fabric_facts and c.fabric_facts != "UNKNOWN":
        qual += 8
    if c.return_policy != "UNKNOWN":
        qual += 7
        reasons.append(f"return policy documented ({c.return_policy})")
    if c.rating is not None:
        if c.rating >= 4.2:
            qual += 5
        elif c.rating < 4.0:
            qual += 1
            reasons.append(f"rating {c.rating}/5 flagged mixed")
    else:
        qual += 2  # neutral; unknown rating is not penalized as bad, not rewarded as good

    # 4. Everyday wardrobe versatility (0-15)
    versatile_cats = {"tshirt": 15, "jeans": 15, "polo": 13, "shirt": 14, "jacket": 14, "trousers": 14}
    vers = versatile_cats.get(c.category.lower(), 10)

    # 5. Evidence confidence (0-10)
    conf = 10 if (c.verified_at != "UNKNOWN" and c.price_inr is not None and c.fabric_facts != "UNKNOWN") else 4

    total = afford + aff + qual + vers + conf
    return {
        "product_id": c.product_id,
        "name": c.name,
        "category": c.category,
        "price_inr_private": c.price_inr,
        "affiliate_platform": c.affiliate_platform,
        "affiliated": c.affiliated,
        "social_allowed": c.social_allowed,
        "commission_rate": c.commission_rate,
        "availability": c.availability,
        "score_breakdown": {
            "affordability_25": afford,
            "affiliate_readiness_30": aff,
            "quality_evidence_20": qual,
            "versatility_15": vers,
            "evidence_confidence_10": conf,
        },
        "total_score_100": total,
        "reasons": reasons,
        "risks_and_unknowns": risks,
    }


def rank_candidates(
    candidates: Iterable[ProductCandidate] | None = None,
    *,
    budget_cap_inr: int = BUDGET_CAP_INR,
) -> list[dict[str, Any]]:
    rows = list(candidates) if candidates is not None else load_verified_candidates()
    scored = [score_candidate(c, budget_cap_inr=budget_cap_inr) for c in rows]
    scored.sort(key=lambda r: r["total_score_100"], reverse=True)
    for i, row in enumerate(scored, 1):
        row["rank"] = i
    return scored


def price_free_brief(product_ids: Iterable[str] | None = None) -> dict[str, Any]:
    """Return a strictly price-free, URL-free brief safe for content agents."""
    rows = load_verified_candidates()
    wanted = set(product_ids) if product_ids is not None else {r.product_id for r in rows}
    items = [
        {
            "product_id": r.product_id,
            "category": r.category,
            "fabric_facts": r.fabric_facts,
            "return_policy": r.return_policy,
            "availability": "UNKNOWN (do not promise in-stock)",
            "claim_label": "CONCEPT_INSPIRED_BY_CATALOG",
        }
        for r in rows
        if r.product_id in wanted
    ]
    return {
        "audience": "Indian men 18-35, budget everyday style",
        "price_policy": "PUBLIC CONTENT MUST BE PRICE-FREE (no INR/Rs/MRP/discount/links)",
        "items": items,
    }


def build_chatgpt_prompt_pack(
    *,
    concept_id: str,
    scenes: list[dict[str, str]],
    out_path: str | Path | None = None,
) -> dict[str, Any]:
    """Build an owner-assisted ChatGPT Images prompt pack mapped 1:1 to storyboard scenes."""
    items = []
    for s in scenes:
        prompt = (
            f"{FACELESS_CAST_BLOCK}. "
            f"Outfit: {s['outfit_description']}. "
            f"Pose & framing: {s.get('pose', 'Relaxed upright three-quarter editorial stance, full body visible')}. "
            f"{STUDIO_STYLE_BLOCK}. "
            f"NEGATIVE: {NEGATIVE_BLOCK}."
        )
        items.append({
            "scene_id": s["scene_id"],
            "header_tag": s.get("header_tag", ""),
            "caption_line": s.get("caption_line", ""),
            "outfit_description": s["outfit_description"],
            "aspect_ratio": "9:16 (1080x1920)",
            "source_mode": "OWNER_ASSISTED (ChatGPT Images — no automated API)",
            "expected_filename": f"{s['scene_id']}.png",
            "prompt": prompt,
        })
    pack = {
        "schema": "fitcheck_chatgpt_prompt_pack_v1",
        "concept_id": concept_id,
        "mode": "OWNER_ASSISTED",
        "character_policy": "OR-008: strictly faceless blank featureless face (@wearing.diaries style)",
        "ai_label_policy": "Option B: platform AI toggle at publish time (no baked-in banner)",
        "created_at": _utc_now(),
        "scene_count": len(items),
        "instructions": (
            "Generate each scene in ChatGPT Images using the exact prompt below, save each image as "
            "<expected_filename> in the run's chatgpt_images/ folder, then run chatgpt_asset_ingest.py "
            "to validate dimensions/SHA-256 and build the provenance manifest before rendering."
        ),
        "scenes": items,
    }
    if out_path is not None:
        p = Path(out_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return pack
