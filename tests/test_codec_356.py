
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
