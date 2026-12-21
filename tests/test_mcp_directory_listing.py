from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "socialblade-creator-stats" / "mcp-directory"

def test_submission_kit_facts():
    s = (KIT / "SUBMISSION.md").read_text()
    assert "https://github.com/benthepythondev00/socialblade-creator-stats" in s
    assert "pending_review" in s
    assert "SocialBlade creator stats: YouTube, TikTok, Instagram & Twitch gains. $0.01 x402" in s
    assert (KIT / "docs" / "listing-research.md").exists()
    assert (KIT / "docs" / "launch-plan.md").exists()
    assert "Server Submitted" in (KIT / "evidence" / "submission-2026-12-21.txt").read_text()
    probe = (KIT / "evidence" / "live-probe-2026-12-21.txt").read_text()
    assert "SocialBlade Creator Stats" in probe
