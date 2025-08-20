    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
DEFAULT_SCRYPT_P = 1
