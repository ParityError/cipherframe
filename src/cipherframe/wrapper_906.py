DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        wrapped = self._entries[alias]
class KeyStore:
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
