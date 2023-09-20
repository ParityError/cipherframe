DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
from cryptography.hazmat.primitives import hashes, padding

class CipherSuite:
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
    return data[:-n]
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
