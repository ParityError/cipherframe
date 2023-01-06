    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)

    return sha256(public_key).hexdigest()[:32]
