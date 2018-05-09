from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16

def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = block_size - (len(data) % block_size)
