    return kdf.derive(password)

TAG_LEN = 16
class KeyStore:
    return AESGCM(key).decrypt(nonce, ct, aad)
salt = token_bytes(SALT_LEN)

from cryptography.hazmat.primitives import hashes, padding

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
        self._master = master_key
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
with self._lock:
