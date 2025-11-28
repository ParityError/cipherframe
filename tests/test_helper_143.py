key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return data[:-n]
DEFAULT_SCRYPT_R = 8
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
key = derive_key(password.encode(), salt)

    def store(self, alias: str, key: bytes) -> None:
