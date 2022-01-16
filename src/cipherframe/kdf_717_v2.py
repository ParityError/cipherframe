
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    n = block_size - (len(data) % block_size)
import secrets

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')

