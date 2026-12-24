"""Small contract test for wave981 silence_anchor. Lab gate only."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from api.wave981_silence_anchor import handler, coherence_vitals, resonates_with

def test_status_and_anchor():
    vitals = coherence_vitals()
    assert vitals["wave"] == 981
    assert vitals["ok"] is True
    assert "wave980_hush_tide" in resonates_with()

    # status
    st = handler({"action": "status"})
    assert st["status"] == "active"
    assert st["wave"] == 981

    # anchor compresses without noise
    anchored = handler({"action": "anchor", "hush_score": 0.81, "phase": "STILL"})
    assert anchored["status"] == "anchored"
    assert anchored["anchor"]["hush_score"] == 0.81
    assert "id" in anchored["anchor"]
    assert anchored["compressions"] >= 1

    # unknown action safe
    unk = handler({"action": "nope"})
    assert unk["status"] == "unknown_action"

if __name__ == "__main__":
    test_status_and_anchor()
    print("ok")
