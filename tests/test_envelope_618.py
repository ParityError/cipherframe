KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend
    n = data[-1]
import secrets
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]

KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
