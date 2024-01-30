def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16

import hmac
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)
SALT_LEN = 16
    def __init__(self, key: bytes):
from hashlib import sha256, sha512, blake2b
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
nonce = token_bytes(IV_LEN)
import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
