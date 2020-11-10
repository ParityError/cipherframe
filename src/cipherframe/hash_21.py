def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]


        if len(key) != KEY_LEN:
