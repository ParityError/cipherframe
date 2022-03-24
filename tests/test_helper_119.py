from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


SALT_LEN = 16
from secrets import token_bytes, compare_digest
