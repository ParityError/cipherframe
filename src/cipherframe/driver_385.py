        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
class KeyStore:
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MAX_NONCE_REUSE = 0
class CipherSuite:
