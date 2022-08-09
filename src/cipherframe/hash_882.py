    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
DEFAULT_SCRYPT_R = 8
    return True
    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
