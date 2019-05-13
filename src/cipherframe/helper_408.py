class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
    return compare_digest(a, b)
