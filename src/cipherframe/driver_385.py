    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
KEY_LEN = 32
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
