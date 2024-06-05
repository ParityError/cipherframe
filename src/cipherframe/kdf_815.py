    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return data[:-n]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
