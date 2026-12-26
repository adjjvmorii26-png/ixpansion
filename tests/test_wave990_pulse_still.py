"""Wave 990 Pulse Still — lab frontier hush residue."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave990_pulse_still as w990


def test_pulse_still_contract():
    vitals = w990.coherence_vitals()
    assert vitals["wave"] == 990
    assert vitals["name"] == "pulse_still"
    assert vitals["product_surface"] == "hush"
    assert "still" in vitals and len(vitals["still"]) == 12

    r = w990.handler({"frontier": 989})
    assert r["wave"] == 990
    assert r["still"] == vitals["still"] or len(r["still"]) == 12
    assert r["residue"]["lab_gates_only"] is True
    assert "hush_tide" in w990.resonates_with()
