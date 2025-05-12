
        self._entries[alias] = wrapped
    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)

logger = logging.getLogger(__name__)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
