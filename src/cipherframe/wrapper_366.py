raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives import hashes, padding
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data[:-n]

from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)

        self.store(alias, new_key)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries: dict[str, bytes] = {}
