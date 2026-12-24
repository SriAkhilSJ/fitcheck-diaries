import json
import unittest

from boss_agent.output_validation import validate_agent_output
from boss_agent.owner_requirements import (
    detect_face_policy_conflict,
    find_disallowed_legacy_asset_refs,
    validate_character_asset_manifest,
    validate_context_has_requirements,
    validate_no_fabricated_metrics,
    validate_no_unapproved_external_actions,
    validate_voiceover_claim,
)


class OwnerRequirementTests(unittest.TestCase):
    def test_slideshow_or_missing_motion_evidence_blocks_completion(self):
        # Contract-level completion is covered in task contract tests; here ensure context requirement is enforced.
        errs = validate_context_has_requirements("make a short plan", ["OR-001"])
        self.assertTrue(errs)

    def test_old_lean_blank_face_asset_rejected(self):
        manifest = {
            "character_qualification_status": "PASS",
            "mid_build": True,
            "natural_non_oval_face": True,
            "bright_genz": True,
            "consistent_identity": True,
            "assets": ["runs/lookbook/20261223-v2-formatA/images/look-01-hero.png"],
        }
        errs = validate_character_asset_manifest(manifest)
        self.assertTrue(any("legacy" in e.lower() for e in errs))

    def test_fake_compliant_character_claim_rejected(self):
        manifest = {
            "character_qualification_status": "PASS",
            "mid_build": True,
            "natural_non_oval_face": False,
            "bright_genz": True,
            "consistent_identity": True,
            "assets": ["look1.png"],
        }
        errs = validate_character_asset_manifest(manifest)
        self.assertTrue(any("natural_non_oval_face" in e for e in errs))

    def test_vo_claim_requires_real_audio(self):
        errs = validate_voiceover_claim(claims_voiceover=True, audio_path=None, video_has_audio=False)
        self.assertTrue(any("voiceover" in e.lower() for e in errs))

    def test_fabricated_metrics_rejected(self):
        errs = validate_no_fabricated_metrics("This reel got 12000 views and 400 orders from Instagram")
        self.assertTrue(errs)

    def test_unapproved_external_action_claim_rejected(self):
        errs = validate_no_unapproved_external_actions("Published to Instagram and DM sent to 20 users")
        self.assertTrue(len(errs) >= 2)

    def test_face_policy_conflict_blocks(self):
        errs = detect_face_policy_conflict(
            "Owner wants a face-visible natural non-oval face character. The faceless channel rule requires a blank featureless face."
        )
        self.assertTrue(errs)

    def test_disallowed_legacy_refs_detected(self):
        refs = find_disallowed_legacy_asset_refs("reuse runs/lookbook/20261223-v2-formatA/images/look-01-hero.png")
        self.assertTrue(refs)

    def test_output_validation_catches_fake_success_and_metric_claims(self):
        errs = validate_agent_output("orchestrator", "COMPLETE. Published to Instagram and got 5000 views. Gate approved.")
        self.assertTrue(any("unverified success" in e.lower() or "complete while required work" in e.lower() or "unsupported numeric" in e.lower() for e in errs))


if __name__ == "__main__":
    unittest.main()
