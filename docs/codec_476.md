nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MIN_PBKDF2_ITERATIONS = 480_000
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = block_size - (len(data) % block_size)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
