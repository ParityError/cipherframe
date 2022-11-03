from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12

    def __init__(self, key: bytes):
import hashlib
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        return decrypt(self._key, blob, aad)
