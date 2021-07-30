def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
