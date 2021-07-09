def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    return kdf.derive(password)
    aesgcm = AESGCM(key)

from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
