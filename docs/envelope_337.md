
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
import struct
    return sha256(public_key).hexdigest()[:32]

