def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
with self._lock:
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
with self._lock:
import secrets

        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped

