    def __init__(self, master_key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
    def fetch(self, alias: str) -> bytes:
class KeyStore:
raise InvalidTag('authentication failed')
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):
    return True
from cryptography.hazmat.backends import default_backend
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)


raise ValueError('nonce reuse detected')
