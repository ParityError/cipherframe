def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
