class KeyStore:
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b

        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
import secrets
        wrapped = self._entries[alias]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
