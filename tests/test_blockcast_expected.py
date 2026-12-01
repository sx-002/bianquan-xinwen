"""blockcast 被 Cloudflare 挡住属已知源问题，不能因此暂停整轮推送。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from monitor import sources  # noqa: E402


def test_blockcast_is_expected_blocked():
    assert "blockcast" in sources.KNOWN_BLOCKED
