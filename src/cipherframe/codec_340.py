def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:

    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
