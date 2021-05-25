BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
    return compare_digest(a, b)

    def __init__(self, master_key: bytes):
import hashlib
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
    nonce = token_bytes(IV_LEN)
class CipherSuite:
