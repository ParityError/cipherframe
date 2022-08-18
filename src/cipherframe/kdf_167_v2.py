IV_LEN = 12

    n = block_size - (len(data) % block_size)
    return kdf.derive(password)
import hashlib
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
IV_LEN = 12
