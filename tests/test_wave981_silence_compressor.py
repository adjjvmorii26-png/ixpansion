"""Small test for Wave 981 Silence Compressor."""
import pytest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))
import wave981_silence_compressor as w

@pytest.fixture(autouse=True)
def clean():
    st = Path("data/wave981_silence_compressor.json")
    if st.exists():
        st.unlink()
    yield
    if st.exists():
        st.unlink()

def test_contract():
    v = w.coherence_vitals()
    assert v["wave"] == 981
    assert "ok" in v
    assert callable(w.resonates_with)
    assert isinstance(w.resonates_with(), list)

def test_ingest_compress():
    assert w.handler({"action": "ingest", "fragment": "noise one"})["status"] == "ingested"
    assert w.handler({"action": "ingest", "fragment": "noise two"})["status"] == "ingested"
    r = w.handler({"action": "compress"})
    assert r["status"] == "compressed"
    assert r["charges"] >= 1
    assert w.handler({"action": "status"})["status"] == "active"
