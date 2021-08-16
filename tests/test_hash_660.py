def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16

            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
    n = data[-1]
MAX_NONCE_REUSE = 0
