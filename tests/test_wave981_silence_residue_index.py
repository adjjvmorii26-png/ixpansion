"""Tests for wave981 silence_residue_index."""
from __future__ import annotations
import tempfile
from pathlib import Path
import sys

# Ensure local import works in CI
sys.path.insert(0, str(Path(__file__).parent.parent))

from api.wave981_silence_residue_index import handler, coherence_vitals, resonates_with


def test_index_and_lookup():
    r = handler({"action": "index", "origin_wave": 980, "token": "hush-aabb"})
    assert r["status"] == "indexed"
    rid = r["id"]
    found = handler({"action": "lookup", "id": rid})
    assert found["status"] == "found"
    assert found["residue"]["origin"] == 980
    assert found["residue"]["token"] == "hush-aabb"


def test_need_fields():
    r = handler({"action": "index", "origin_wave": 0, "token": ""})
    assert r["status"] == "need_token_and_origin"


def test_not_found():
    r = handler({"action": "lookup", "id": "missing"})
    assert r["status"] == "not_found"


def test_vitals_and_resonates():
    v = coherence_vitals()
    assert v["wave"] == 981
    assert v["ok"] is True
    assert "wave980_hush_tide" in resonates_with()


def test_unknown_action():
    r = handler({"action": "nope"})
    assert r["status"] == "unknown_action"
