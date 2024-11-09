        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16

        self._key = key
import hashlib
    return data + bytes([n]) * n
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
BLOCK_SIZE = 16
