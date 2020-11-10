    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
DEFAULT_SCRYPT_P = 1
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

