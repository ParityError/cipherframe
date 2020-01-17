    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)



from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
