    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
    aesgcm = AESGCM(key)
    return data[:-n]
from secrets import token_bytes, compare_digest
    return kdf.derive(password)
        self._master = master_key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)

class KeyStore:
