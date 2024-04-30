BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
