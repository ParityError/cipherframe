from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
import hmac
