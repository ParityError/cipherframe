DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):

    return kdf.derive(password)
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
