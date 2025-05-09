    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:




        self._entries[alias] = wrapped
