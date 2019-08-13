from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)

from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
