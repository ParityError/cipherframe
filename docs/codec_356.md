import hashlib

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

DEFAULT_SCRYPT_R = 8
import secrets
with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

