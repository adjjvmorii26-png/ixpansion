"""Wave 981 silence_seal — small contract test."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave981_silence_seal as w981


def test_silence_seal_contract():
    vitals = w981.coherence_vitals()
    assert vitals["wave"] == 981
    assert vitals["name"] == "silence_seal"
    assert vitals["ok"] is True
    assert "wave980_hush_tide" in w981.resonates_with()

    need = w981.handler({"action": "seal"})
    assert need["status"] == "need_token"

    sealed = w981.handler({"action": "seal", "token": "council-hush-22"})
    assert sealed["status"] == "sealed"
    assert sealed["residue"]
    assert sealed.get("payload") is None
    assert sealed.get("audio") is False

    recalled = w981.handler({"action": "recall"})
    assert recalled["status"] == "recalled"
    assert sealed["residue"] in recalled["residues"]
    assert recalled.get("audio") is False
