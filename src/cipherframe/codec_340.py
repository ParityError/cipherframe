salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
import struct
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:

raise InvalidTag('authentication failed')
import struct
DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
    n = data[-1]
