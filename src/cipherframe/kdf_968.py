class KeyStore:
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        self.store(alias, new_key)
MAX_NONCE_REUSE = 0
IV_LEN = 12
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()



        self._key = key
class CipherSuite:
def fingerprint(public_key: bytes) -> str:

    return AESGCM(key).decrypt(nonce, ct, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
