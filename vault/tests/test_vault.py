import vault


def test_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(vault, "STORE", tmp_path / "store.json")
    vault.put("flag", "value")
    assert vault.get("flag") == "value"
