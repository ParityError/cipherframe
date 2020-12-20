    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
SALT_LEN = 16
KEY_LEN = 32
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:


def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    n = block_size - (len(data) % block_size)
