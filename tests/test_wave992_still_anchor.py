"""Wave 992 Still Anchor — small contract test."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave992_still_anchor as w992

def test_still_anchor_contract():
    v = w992.coherence_vitals()
    assert v["wave"] == 992
    assert v["module"] == "wave992_still_anchor"
    assert v["ok"] is True
    assert isinstance(w992.resonates_with(), list)
    assert len(w992.resonates_with()) >= 1

    a = w992.handler({"action": "anchor", "note": "pulse_silence", "weight": 0.5})
    assert a["status"] == "anchored"
    assert a["charge"] > 0

    att = w992.handler({"action": "attest"})
    assert att["status"] == "attested"
    assert "presence" in att
    assert "note" not in att["presence"]  # non-replay: compressed presence only

    st = w992.handler({"action": "status"})
    assert st["status"] == "still"
    assert st["wave"] == 992
