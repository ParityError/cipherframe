    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1

    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
