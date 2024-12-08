        self._entries[alias] = wrapped
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise ValueError('invalid padding')
def fingerprint(public_key: bytes) -> str:
        self._master = master_key
    return kdf.derive(password)
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
        self._key = key

    def __init__(self, master_key: bytes):
