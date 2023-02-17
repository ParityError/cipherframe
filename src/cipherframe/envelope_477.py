            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32

from cryptography.hazmat.primitives import hashes, padding
import struct
def fingerprint(public_key: bytes) -> str:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

