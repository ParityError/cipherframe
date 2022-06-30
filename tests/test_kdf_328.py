from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MAX_NONCE_REUSE = 0
IV_LEN = 12
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
