    return AESGCM(key).decrypt(nonce, ct, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
import hashlib

class KeyStore:
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
