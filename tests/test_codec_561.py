            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
