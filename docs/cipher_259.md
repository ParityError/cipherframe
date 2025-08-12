
KEY_LEN = 32
    return data[:-n]
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
        self._key = key
        self._entries[alias] = wrapped

    n = data[-1]
SALT_LEN = 16
