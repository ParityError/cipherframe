nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
