"""Tests for wave983 hush_capacitor — pure, no network, silence surface."""
from __future__ import annotations

from api.wave983_hush_capacitor import handler, coherence_vitals, resonates_with, _digest


def test_status_is_silence():
    r = handler({"action": "status"})
    assert r["wave"] == 983
    assert r["product_surface"] == "silence"
    assert r["organ"] == "hush_capacitor"
    assert r["threshold"] == 0.66


def test_charge_discards_payload():
    r = handler({"payload": {"loud": True, "data": "secret-noise"}, "charge": 0.1, "delta": 0.2})
    assert r["status"] == "charged"
    assert r["stored"] is False
    assert r["product_surface"] == "silence"
    assert r["charge"] == 0.3
    assert len(r["residue"]) == 16
    assert "secret-noise" not in str(r)


def test_discharge_below_threshold_holds():
    r = handler({"action": "discharge", "charge": 0.4})
    assert r["status"] == "held"
    assert r["product_surface"] == "silence"
    assert "residue" not in r


def test_discharge_above_threshold():
    r = handler({"action": "discharge", "charge": 0.8})
    assert r["status"] == "discharged"
    assert r["stored"] is False
    assert len(r["residue"]) == 16
    assert r["product_surface"] == "silence"


def test_digest_deterministic():
    a = _digest({"x": 1, "y": 2})
    b = _digest({"y": 2, "x": 1})
    assert a == b


def test_coherence_vitals():
    v = coherence_vitals()
    assert v["wave"] == 983
    assert v["name"] == "hush_capacitor"
    assert v["product_surface"] == "silence"
    assert "module_health" in v


def test_resonates_with_prior():
    links = resonates_with()
    assert "wave982_silence_membrane" in links
    assert "wave671_harmony_braid" in links
