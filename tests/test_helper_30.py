from hashlib import sha256, sha512, blake2b
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
