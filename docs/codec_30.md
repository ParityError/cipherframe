    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return encrypt(self._key, plaintext, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0
    def __init__(self, master_key: bytes):
