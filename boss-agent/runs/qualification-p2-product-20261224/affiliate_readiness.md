# Affiliate Readiness Classification — `qualification-p2-product-20261224`

**Audit rule:** Never claim monetization readiness when `affiliated=true`, `social_media_publishers_allowed=true`, tracking URL, or commission is `UNKNOWN`.

| Rank | Product ID | Classification | Price (Private) | `affiliated` | `social_allowed` | Commission | Tracking URL | Availability | Action Required Before Affiliate Claim |
|---:|---|---|---:|---|---|---|---|---|---|
| **#1** | `beyoung_black_jeans` | **AFFILIATE_QUALIFIED_PENDING_URL** | ₹998 | `True` | `True` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | Generate tracked link via owner-approved `link_activate` token & check live stock |
| **#2** | `beyoung_white_polo` | **CONCEPT_CANDIDATE_NEEDS_LINK_CHECK** | ₹599 | `UNKNOWN` | `True` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | Run `cuelinks_convert_link` check (needs `affiliated=true`) |
| **#3** | `levis_white_tee` | **CONCEPT_CANDIDATE_NEEDS_VERIFICATION** | ₹421 | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | Re-verify Myntra via Earnly manual link & social eligibility |
| **#4** | `spectator_white_tee` | **EXCLUDED** | ₹100 | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` | Excluded due to mixed `3.8/5` rating & Earnly manual-only constraints |

**Public content rule:** Zero prices, MRPs, discounts, ratings, or URLs appear in the Reel script, captions, or overlays.
**AI disclosure rule (Owner Decision Option B, 2026-12-24):** Native Instagram platform AI content toggle ON at publish time (`is_ai_generated=true`); no baked-in caption/video AI banner.
