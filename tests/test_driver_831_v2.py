    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
from cryptography.hazmat.primitives import hashes, padding

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

DEFAULT_SCRYPT_R = 8
