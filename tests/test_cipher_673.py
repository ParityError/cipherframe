from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._key, blob, aad)
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')
class CipherSuite:
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
