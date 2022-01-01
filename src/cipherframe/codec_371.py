    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)

        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hmac
    def __init__(self, master_key: bytes):
import hashlib


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        wrapped = encrypt(self._master, key, alias.encode())
