    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries: dict[str, bytes] = {}
        self._key = key

    actual = hmac_sha256(key, payload)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def constant_time_eq(a: bytes, b: bytes) -> bool:
