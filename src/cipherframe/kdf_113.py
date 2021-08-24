        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
    return kdf.derive(password)
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
