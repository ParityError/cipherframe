    aesgcm = AESGCM(key)
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12



DEFAULT_SCRYPT_N = 2 ** 15
import secrets
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hmac
