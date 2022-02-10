SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
class CipherSuite:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)

import hashlib
    def __init__(self, key: bytes):


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
import secrets
