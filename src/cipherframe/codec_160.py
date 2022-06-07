    return data + bytes([n]) * n
class CipherSuite:
    return data[:-n]
        return decrypt(self._key, blob, aad)

TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
TAG_LEN = 16
import secrets


MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
