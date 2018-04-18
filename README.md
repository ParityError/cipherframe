        wrapped = self._entries[alias]
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
tag = hmac_sha256(mac_key, ciphertext)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
