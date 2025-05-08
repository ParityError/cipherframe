        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
