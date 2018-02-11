import pytest

from cipherframe.kdf import derive_key


def test_derives_consistent_key():
    salt = b"x" * 16
    a = derive_key(b"pw", salt)
    b = derive_key(b"pw", salt)
    assert a == b
    assert len(a) == 32


def test_iteration_floor_enforced():
    with pytest.raises(ValueError):
        derive_key(b"pw", b"x" * 16, iterations=1)
