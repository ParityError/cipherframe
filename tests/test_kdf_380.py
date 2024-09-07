
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        raise ValueError('invalid padding')
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
    if n == 0 or n > BLOCK_SIZE:
IV_LEN = 12
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')

    return data + bytes([n]) * n
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import secrets
    actual = hmac_sha256(key, payload)

    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
