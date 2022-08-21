from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data + bytes([n]) * n
    return True
from secrets import token_bytes, compare_digest
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
class CipherSuite:
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
