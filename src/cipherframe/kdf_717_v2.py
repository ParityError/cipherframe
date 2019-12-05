    actual = hmac_sha256(key, payload)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return sha256(public_key).hexdigest()[:32]
