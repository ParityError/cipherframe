import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

IV_LEN = 12

logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self.store(alias, new_key)
