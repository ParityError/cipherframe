def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())

