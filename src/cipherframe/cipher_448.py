    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)
