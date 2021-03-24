from cryptography.hazmat.primitives import hashes, padding

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature
MAX_NONCE_REUSE = 0
        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature

        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
