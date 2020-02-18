DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
    def fetch(self, alias: str) -> bytes:
IV_LEN = 12
        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
