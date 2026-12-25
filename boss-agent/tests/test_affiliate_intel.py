"""Tests for Phase 2 Real Affiliate Product Intelligence & ChatGPT prompt pack."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from boss_agent import affiliate_intel


class AffiliateIntelTests(unittest.TestCase):
    def test_loads_verified_catalog_with_honest_unknowns(self) -> None:
        cands = affiliate_intel.load_verified_candidates()
        self.assertGreaterEqual(len(cands), 4)
        for c in cands:
            self.assertEqual(c.commission_rate, "UNKNOWN")
            self.assertEqual(c.availability, "UNKNOWN")
            self.assertIn("UNKNOWN", c.product_url)

    def test_ranking_prioritizes_affiliate_readiness_and_flags_mixed_rating(self) -> None:
        ranked = affiliate_intel.rank_candidates()
        self.assertEqual(ranked[0]["rank"], 1)
        # Beyoung black jeans has affiliated=true + social allowed + 7-day returns -> top tier
        top_ids = {r["product_id"] for r in ranked[:2]}
        self.assertIn("beyoung_black_jeans", top_ids)
        # SPECTATOR tee has mixed 3.8 rating -> explicitly flagged in risks
        spec = next(r for r in ranked if r["product_id"] == "spectator_white_tee")
        self.assertTrue(any("3.8" in x for x in spec["risks_and_unknowns"]))

    def test_price_free_brief_strips_prices_and_urls(self) -> None:
        brief = affiliate_intel.price_free_brief()
        dumped = json.dumps(brief)
        for forbidden in ("421", "998", "599", "2499", "http://", "https://"):
            self.assertNotIn(forbidden, dumped)

    def test_chatgpt_prompt_pack_faceless_and_owner_assisted(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "prompt_pack.json"
            pack = affiliate_intel.build_chatgpt_prompt_pack(
                concept_id="CON-1",
                scenes=[
                    {
                        "scene_id": "scene_01_hook",
                        "header_tag": "3 EASY FITS",
                        "caption_line": "Simple daily winter combos!",
                        "outfit_description": "white crew-neck tee, black regular-fit jeans, olive overshirt",
                    }
                ],
                out_path=out,
            )
            self.assertTrue(out.is_file())
            self.assertEqual(pack["mode"], "OWNER_ASSISTED")
            self.assertIn("blank featureless face", pack["scenes"][0]["prompt"])
            self.assertIn("platform_toggle_only" if "platform_toggle_only" in json.dumps(pack) else "Option B", json.dumps(pack))


if __name__ == "__main__":
    unittest.main()
