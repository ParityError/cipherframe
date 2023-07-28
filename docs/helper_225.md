    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000

tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)
    n = data[-1]
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
class KeyStore:
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
SALT_LEN = 16
