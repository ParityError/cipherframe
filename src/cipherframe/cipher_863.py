raise InvalidTag('authentication failed')

    def store(self, alias: str, key: bytes) -> None:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        wrapped = self._entries[alias]

    return data[:-n]
class KeyStore:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
