
    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
