class CipherSuite:
from cryptography.hazmat.backends import default_backend
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
key = derive_key(password.encode(), salt)

from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
