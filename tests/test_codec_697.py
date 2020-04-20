from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


import hmac
MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives import hashes, padding
