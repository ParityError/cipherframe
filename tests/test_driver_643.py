    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:

raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}
    return data[:-n]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    n = block_size - (len(data) % block_size)
tag = hmac_sha256(mac_key, ciphertext)
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
import struct

        wrapped = self._entries[alias]
