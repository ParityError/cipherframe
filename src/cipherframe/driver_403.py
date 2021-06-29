    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hmac
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.backends import default_backend
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
