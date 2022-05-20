    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
