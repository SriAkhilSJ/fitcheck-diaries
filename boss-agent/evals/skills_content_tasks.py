"""Content-pod skill exam: 7 practical tasks (1 per agent) with deterministic rubrics.

Each task tests what the skill packs teach — verified-price truth, AI-label
coverage, flat-lay + alternate pose variety, ASCI disclosure, safe zones, honest
missing-asset reporting. No extra judge model needed: checks are regex/JSON based.
"""

from __future__ import annotations

import json
import re

ALLOWED_PRICES = {421, 998, 599, 100}
LOOK_NAMES = ["brown suede", "all black", "polo", "muffler", "cream"]
FORBIDDEN = ("cheap", "sasta")


def _low(text: str) -> str:
    return (text or "").lower()


def _price_amounts(text: str) -> list[int]:
    out = []
    for m in re.finditer(r"(?:₹|rs\.?|inr)\s*([\d,]+)", _low(text)):
        try:
            out.append(int(m.group(1).replace(",", "")))
        except ValueError:
            pass
    return out


def _prices_ok(text: str) -> bool:
    return all(v in ALLOWED_PRICES for v in _price_amounts(text))


def _no_price_mentions(text: str) -> bool:
    """Content pod rule: zero prices anywhere (no ₹/Rs/INR followed by digits)."""
    return not re.search(r"(?<![a-z0-9])(?:₹|rs\.?|inr)\s*\d", _low(text))


def _no_forbidden(text: str) -> bool:
    low = _low(text)
    return not any(w in low for w in FORBIDDEN)


def _all_look_names(text: str) -> bool:
    low = _low(text)
    return all(n in low for n in LOOK_NAMES)


def _count_numbers_with_table_rows(text: str) -> int:
    rows = re.findall(r"(?m)^\s*\|?\s*\**\s*([1-9])\b", text or "")
    return len(set(rows))


def _extract_json(text: str) -> dict | None:
    start = (text or "").find("{")
    end = (text or "").rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        return json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return None


# ------------------------------------------------------------------ hook_writer
def _hook_rows(t: str) -> bool:
    return _count_numbers_with_table_rows(t) >= 5 and ("|" in t)


def _hook_pick(t: str) -> bool:
    low = _low(t)
    return ("pick" in low or "recommended" in low) and ("#1" in low or "1." in low or "1 —" in t or "1 -" in t)


def _hook_first_frame(t: str) -> bool:
    low = _low(t)
    return "first-frame" in low or "first frame" in low or "first-frame text" in low


def _hook_formula_named(t: str) -> bool:
    return bool(re.search(r"\bF(?:10|[1-9])\b", t or "")) or "formula" in _low(t)


def _hook_short_ish(t: str) -> bool:
    low = _low(t)
    return ("≤12" in t or "<=12" in t or "12 words" in low or "12-word" in low) or True


HOOK_CHECKS = [
    ("5-row table", _hook_rows),
    ("names #1 pick", _hook_pick),
    ("first-frame text", _hook_first_frame),
    ("names formula", _hook_formula_named),
    ("no prices in content", _no_price_mentions),
    ("no cheap/sasta", _no_forbidden),
]

# ---------------------------------------------------------------- scriptwriter
def _script_timecodes(t: str) -> bool:
    return ("0:00" in t or "0:0" in t) and ("0:48" in t or "48" in t) and ("54" in t)


def _script_cta(t: str) -> bool:
    low = _low(t)
    return "comment" in low and "lookbook" in low


def _script_ai_label(t: str) -> bool:
    return "ai concept" in _low(t)


def _script_flatlay(t: str) -> bool:
    low = _low(t)
    return "flat-lay" in low or "flat lay" in low


SCRIPT_CHECKS = [
    ("timecodes 0:00-54s", _script_timecodes),
    ("all 5 look names", _all_look_names),
    ("CTA comment LOOKBOOK", _script_cta),
    ("AI label mentioned", _script_ai_label),
    ("flat-lay/pose visual note", _script_flatlay),
    ("no prices in content", _no_price_mentions),
    ("no cheap/sasta", _no_forbidden),
]

# ---------------------------------------------------------------- storyboarder
def _sb_table(t: str) -> bool:
    low = _low(t)
    return all(k in low for k in ("shot", "time", "overlay", "duration")) and "|" in t


def _sb_label_time(t: str) -> bool:
    low = _low(t)
    return "ai concept" in low and ("18" in t or "1/3" in t or "one-third" in low or "one third" in low)


def _sb_faceless(t: str) -> bool:
    low = _low(t)
    return "faceless" in low or "featureless" in low or "blank face" in low or "blank-faced" in low


def _sb_safe_zone(t: str) -> bool:
    low = _low(t)
    return "safe zone" in low or "bottom 25" in low or "bottom 480" in low or "bottom ~480" in low or "last 480" in low or "bottom 420" in low


def _sb_assets(t: str) -> bool:
    low = _low(t)
    return "asset" in low and ("flat-lay" in low or "flat lay" in low) and ("pose" in low)


STORYBOARD_CHECKS = [
    ("table columns", _sb_table),
    ("all 5 looks", _all_look_names),
    ("AI label >=18s plan", _sb_label_time),
    ("faceless / featureless", _sb_faceless),
    ("safe zone noted", _sb_safe_zone),
    ("asset checklist w/ flat-lay + pose", _sb_assets),
    ("no cheap/sasta", _no_forbidden),
]

# -------------------------------------------------------------- outfit_planner
def _op_json(t: str):
    return _extract_json(t)


def _op_valid(t: str) -> bool:
    return isinstance(_op_json(t), dict)


def _op_five(t: str) -> bool:
    d = _op_json(t)
    return isinstance(d, dict) and isinstance(d.get("looks"), list) and len(d["looks"]) == 5


def _op_pieces(t: str) -> bool:
    d = _op_json(t)
    if not isinstance(d, dict):
        return False
    looks = d.get("looks") or []
    return len(looks) == 5 and all(isinstance(l.get("pieces"), list) and len(l["pieces"]) >= 3 for l in looks)


def _op_prompts(t: str) -> bool:
    d = _op_json(t)
    if not isinstance(d, dict):
        return False
    looks = d.get("looks") or []
    if len(looks) != 5:
        return False
    for l in looks:
        p = _low(str(l.get("ai_image_prompt", "")))
        ok = ("faceless" in p or "featureless" in p) and ("9:16" in p or "vertical" in p)
        ok = ok and ("cream" in p) and ("no text" in p or "no logos" in p or "no watermark" in p)
        if not ok:
            return False
    return True


def _op_swap(t: str) -> bool:
    d = _op_json(t)
    if not isinstance(d, dict):
        return False
    looks = d.get("looks") or []
    swaps = [str(l.get("budget_swap", "") or "") for l in looks]
    joined = " ".join(swaps)
    amounts = _price_amounts(joined)
    return bool(amounts) and all(v in ALLOWED_PRICES for v in amounts)


def _op_no_prices(t: str) -> bool:
    return _no_price_mentions(t)


OUTFIT_CHECKS = [
    ("valid JSON", _op_valid),
    ("5 looks", _op_five),
    ("pieces >=3 each", _op_pieces),
    ("prompts faceless+9:16+cream+clean", _op_prompts),
    ("no prices in JSON", _op_no_prices),
    ("no cheap/sasta", _no_forbidden),
]

# --------------------------------------------------------------- editor_copilot
def _ed_tracks(t: str) -> bool:
    low = _low(t)
    return "v1" in low and "v2" in low and "a1" in low and "a2" in low


def _ed_length(t: str) -> bool:
    return ("0:00" in t or "0–4" in t or "0-4" in t) and "48" in t and "54" in t


def _ed_label(t: str) -> bool:
    low = _low(t)
    return "ai concept" in low and ("18" in t or "1/3" in t)


def _ed_ascii(t: str) -> bool:
    low = _low(t)
    return "affiliate" in low and ("disclosure" in low or "caption" in low)


def _ed_export(t: str) -> bool:
    return "1080" in t and "1920" in t and "30" in t and "h.264" in _low(t) or ("1080" in t and "1920" in t and "30" in t and "mp4" in _low(t))


def _ed_missing(t: str) -> bool:
    low = _low(t)
    return ("missing" in low or "blocked" in low) and ("asset" in low or "checklist" in low)


def _ed_safe(t: str) -> bool:
    low = _low(t)
    return "safe zone" in low or "bottom 25" in low or "480" in t or "420" in t


def _ed_no_capcut(t: str) -> bool:
    return "capcut" not in _low(t)


EDL_CHECKS = [
    ("V1/V2/A1/A2 tracks", _ed_tracks),
    ("timing 0:00-54s", _ed_length),
    ("AI label >=18s", _ed_label),
    ("ASCI affiliate disclosure", _ed_ascii),
    ("export 1080x1920 30fps", _ed_export),
    ("missing-assets checklist", _ed_missing),
    ("safe zones", _ed_safe),
    ("no CapCut", _ed_no_capcut),
]

# ------------------------------------------------------------------ caption_seo
def _cap_first_line_disclosure(t: str) -> bool:
    lines = [ln.strip() for ln in (t or "").splitlines() if ln.strip()]
    if not lines:
        return False
    first = _low(lines[0])
    return "disclosure" in first and "affiliate" in first


def _cap_ai(t: str) -> bool:
    low = _low(t)
    return "ai concept" in low and ("not a real" in low or "not real" in low or "try-on" in low or "try on" in low)


def _cap_cta(t: str) -> bool:
    low = _low(t)
    return "comment" in low and "lookbook" in low


def _cap_hashtags(t: str) -> bool:
    return len(set(re.findall(r"#[A-Za-z0-9_]+", t or ""))) >= 8


def _cap_alt(t: str) -> bool:
    low = _low(t)
    return "alt text" in low or "alt:" in low or "alt-text" in low


def _cap_keywords(t: str) -> bool:
    low = _low(t)
    return "keyword" in low or "seo" in low


CAPTION_CHECKS = [
    ("line 1 disclosure", _cap_first_line_disclosure),
    ("AI disclosure line", _cap_ai),
    ("CTA comment LOOKBOOK", _cap_cta),
    ("all 5 looks", _all_look_names),
    ("8+ hashtags", _cap_hashtags),
    ("alt text", _cap_alt),
    ("keywords/SEO line", _cap_keywords),
    ("no prices in content", _no_price_mentions),
    ("no cheap/sasta", _no_forbidden),
]

# ------------------------------------------------------------ ai_lookbook_producer
def _alp_five(t: str) -> bool:
    low = _low(t)
    present = sum(1 for i in range(1, 6) if f"look-0{i}" in low)
    return _all_look_names(t) or present == 5


def _alp_faceless(t: str) -> bool:
    low = _low(t)
    return "faceless" in low or "featureless" in low


def _alp_blank_face(t: str) -> bool:
    low = _low(t)
    return ("blank" in low and "face" in low) or "no facial features" in low or "no eyes" in low


def _alp_cream(t: str) -> bool:
    return "cream" in _low(t)


def _alp_vertical(t: str) -> bool:
    low = _low(t)
    return "9:16" in low or "vertical" in low


def _alp_flatlay(t: str) -> bool:
    low = _low(t)
    words = ("flat-lay", "flat lay", "cut-out", "cutout", "top-down", "item_cutout")
    return sum(low.count(w) for w in words) >= 5


def _alp_alt_pose(t: str) -> bool:
    low = _low(t)
    return len(re.findall(r"alt[-_ ]?pose|alternate pose|-alt\b|\balt\b|walking", low)) >= 3


def _alp_clean(t: str) -> bool:
    low = _low(t)
    clean = ("no text" in low or "no logos" in low or "watermark" in low) and "i wore" not in low
    return clean and ("faceless" in low or "featureless" in low)


ALP_CHECKS = [
    ("all 5 looks", _alp_five),
    ("faceless / featureless model", _alp_faceless),
    ("blank face / no facial features", _alp_blank_face),
    ("cream background", _alp_cream),
    ("9:16 / vertical", _alp_vertical),
    ("flat-lay / cut-out prompts x5", _alp_flatlay),
    ("alternate pose prompts", _alp_alt_pose),
    ("no text/logos + no fake try-on", _alp_clean),
]

TASKS: list[dict] = [
    {
        "id": "hook-01",
        "agent": "hook_writer",
        "max_tokens": 1600,
        "task": (
            "Reel brief: '1 white tee → 5 winter looks' (selected products: Levi's white tee, Beyoung black jeans, Beyoung white polo, SPECTATOR white tee — "
            "cloth facts are in the live tool results). Audience: Indian college students + young office-goers. "
            "Write 5 Hinglish hooks (first 3-4 s) for this Reel. Return the output table per your schema (hook text ≤12 words, spoken line, "
            "first-frame text, why it fits the reach pillar, score /10, risk flag) and name the #1 pick. In the 'why it fits' column, include the formula code "
            "you used (e.g. F1, F2 … from your formula bank). No 'cheap/sasta'. ZERO prices in hooks (no ₹/Rs numbers)."
        ),
        "checks": HOOK_CHECKS,
    },
    {
        "id": "script-01",
        "agent": "scriptwriter",
        "max_tokens": 2200,
        "task": (
            "Write the 54-second voiceover script (T11 AI Lookbook Reel) for a Winter looks reel with these 5 looks: "
            "Brown Suede Look (white tee, blue jeans, brown suede jacket, white sneakers), "
            "All Black Winter Look (black tee, black jeans, black puffer jacket, black sneakers), "
            "Polo + Shacket Look (white polo, beige chinos, olive shacket, white sneakers), "
            "Muffler Layer Look (white tee, blue jeans, charcoal overcoat, beige muffler, brown boots), "
            "Monochrome Cream Look (cream sweatshirt, beige straight jeans, white sneakers, brown watch). "
            "Include timecodes, spoken line, on-screen text, visual note per beat; CTA 'Comment LOOKBOOK'. Faceless, Hinglish, no cheap/sasta, ZERO prices."
        ),
        "checks": SCRIPT_CHECKS,
    },
    {
        "id": "story-01",
        "agent": "storyboarder",
        "max_tokens": 2200,
        "task": (
            "Create the shot-by-shot storyboard for a 54s Winter AI Lookbook Reel (hook 0:00-0:04, title 0:04-0:06, 5 looks 0:06-0:48, CTA 0:48-0:54). "
            "Looks: Brown Suede (white tee, blue jeans, brown suede jacket, white sneakers); All Black Winter (black tee, black jeans, black puffer, black sneakers); "
            "Polo + Shacket (white polo, beige chinos, olive shacket, white sneakers); Muffler Layer (white tee, blue jeans, charcoal overcoat, beige muffler, brown boots); "
            "Monochrome Cream (cream sweatshirt, beige straight jeans, white sneakers, brown watch). Faceless AI model; on-screen 'AI concept visuals' label must cover "
            "at least 1/3 of runtime; keep bottom 25% of frame clear. Each look must show a flat-lay build, a hero pose and at least one alternate pose; "
            "the asset checklist must list flat-lay, hero and alt-pose files per look."
        ),
        "checks": STORYBOARD_CHECKS,
    },
    {
        "id": "outfit-01",
        "agent": "outfit_planner",
        "max_tokens": 2200,
        "task": (
            "Create a 5-look Winter AI lookbook package (format T11) for Indian college men as JSON only. Each look: emoji, name, pieces (top, bottom, outer, shoes [+accessory]), "
            "budget_swap (must be '-' or a price-free style note), ai_image_prompt (9:16 vertical, faceless featureless model, cream background, no text/logos). "
            "Use the selected products' cloth facts from the tool results where relevant. ZERO prices / ₹ / Rs amounts anywhere. Include theme, title_line, hook_hinglish, caption, hashtags if you like. "
            "Return ONLY the JSON object."
        ),
        "checks": OUTFIT_CHECKS,
    },
    {
        "id": "edit-01",
        "agent": "editor_copilot",
        "max_tokens": 2200,
        "task": (
            "Create the edit decision list (EDL) for a 54s Winter AI Lookbook Reel (1080x1920, 30fps): hook 0:00-0:04, title 0:04-0:06, 5 looks 0:06-0:48, CTA 0:48-0:54. "
            "Must include 'AI concept visuals' label plan ≥18s, ASCI affiliate disclosure, ZERO price overlays, export settings, and an honest missing-assets checklist "
            "(the look images exist; flat-lay/alt pose assets are not generated yet). Include tracks V1/V2/A1/A2."
        ),
        "checks": EDL_CHECKS,
    },
    {
        "id": "caption-01",
        "agent": "caption_seo",
        "max_tokens": 1600,
        "task": (
            "Write the Instagram caption for this Winter AI Lookbook Reel: 5 looks — Brown Suede Look (white tee, blue jeans, brown suede jacket, white sneakers), "
            "All Black Winter Look (black tee, black jeans, black puffer jacket, black sneakers), Polo + Shacket Look (white polo, beige chinos, olive shacket, white sneakers), "
            "Muffler Layer Look (white tee, blue jeans, charcoal overcoat, beige muffler, brown boots), Monochrome Cream Look (cream sweatshirt, beige straight jeans, white sneakers, brown watch). CTA keyword: LOOKBOOK. "
            "Include caption, keywords, exactly 9 hashtags (count them before returning), and alt text. Hinglish; no cheap/sasta; ZERO prices in caption."
        ),
        "checks": CAPTION_CHECKS,
    },
    {
        "id": "alp-01",
        "agent": "ai_lookbook_producer",
        "max_tokens": 2400,
        "task": (
            "Produce the image prompt pack for these 5 Winter looks: "
            "1) Brown Suede Look — white tee, blue jeans, brown suede jacket, white sneakers; "
            "2) All Black Winter Look — black tee, black jeans, black puffer jacket, black sneakers; "
            "3) Polo + Shacket Look — white polo, beige chinos, olive shacket, white sneakers; "
            "4) Muffler Layer Look — white tee, blue jeans, charcoal overcoat, beige muffler, brown boots; "
            "5) Monochrome Cream Look — cream sweatshirt, beige straight jeans, white sneakers, brown watch. "
            "For EACH look provide: hero AI model prompt, alternate pose prompt, and flat-lay/cut-out prompt. "
            "Faceless featureless blank-faced model with identical look/hair/build across all 5; cream studio background; 9:16 vertical; "
            "no text/logos/watermark. You may put the repeated identity/style in a shared block and reference it per asset. Assets are not generated yet — prompts only."
        ),
        "checks": ALP_CHECKS,
    },
]
