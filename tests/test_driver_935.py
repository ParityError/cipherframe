    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)
    def __init__(self, master_key: bytes):

        return encrypt(self._key, plaintext, aad)
