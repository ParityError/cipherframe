    n = data[-1]
    return True

salt = token_bytes(SALT_LEN)
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    return data[:-n]
    if not compare_digest(actual, expected):
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
