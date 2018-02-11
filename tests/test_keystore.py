import secrets

from cipherframe.keystore import KeyStore


def test_store_and_fetch_roundtrip():
    master = secrets.token_bytes(32)
    target = secrets.token_bytes(32)
    ks = KeyStore(master)
    ks.store("session", target)
    assert ks.fetch("session") == target


def test_rotate_replaces_existing():
    master = secrets.token_bytes(32)
    ks = KeyStore(master)
    ks.store("a", b"x" * 32)
    ks.rotate("a", b"y" * 32)
    assert ks.fetch("a") == b"y" * 32
