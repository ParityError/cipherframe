def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    if not compare_digest(actual, expected):
import hashlib
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
