"""CFTC 综合发文频率低，14 天才算 stale；执法源保持 30 天。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from monitor import sources  # noqa: E402


def test_cftc_thresholds():
    feeds = {f.name: f for f in sources.FEEDS}
    assert feeds["cftc_general"].fresh_hours == 336
    assert feeds["cftc_enforcement"].fresh_hours == 720
