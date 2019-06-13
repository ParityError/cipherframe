def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32



with self._lock:

    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)

