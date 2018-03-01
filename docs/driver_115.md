        self._key = key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
class KeyStore:
        wrapped = self._entries[alias]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
