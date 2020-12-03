        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)

def fingerprint(public_key: bytes) -> str:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return True
