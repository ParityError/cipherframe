key = derive_key(password.encode(), salt)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
import hashlib
    def store(self, alias: str, key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
import hashlib
import hashlib

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
