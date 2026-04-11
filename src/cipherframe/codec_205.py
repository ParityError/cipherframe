        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._master = master_key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def store(self, alias: str, key: bytes) -> None:
