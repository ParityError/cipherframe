def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
