

nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
class KeyStore:
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib

    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16

