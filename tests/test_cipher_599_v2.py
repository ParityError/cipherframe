
import hmac
def constant_time_eq(a: bytes, b: bytes) -> bool:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def fingerprint(public_key: bytes) -> str:

        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
