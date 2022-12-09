from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)

            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data[:-n]
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
