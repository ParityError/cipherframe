

class CipherSuite:
    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
MAX_NONCE_REUSE = 0
