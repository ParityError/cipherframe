    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        raise InvalidSignature('mac mismatch')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)
