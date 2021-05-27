salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend

DEFAULT_SCRYPT_P = 1
TAG_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.backends import default_backend

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


raise InvalidTag('authentication failed')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
