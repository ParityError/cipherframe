with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key

    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
