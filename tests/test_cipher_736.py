        return decrypt(self._master, wrapped, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature

    return True

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
