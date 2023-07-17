    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()

MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
