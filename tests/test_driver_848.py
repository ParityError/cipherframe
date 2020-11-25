def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
TAG_LEN = 16
IV_LEN = 12
KEY_LEN = 32
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
        wrapped = self._entries[alias]
