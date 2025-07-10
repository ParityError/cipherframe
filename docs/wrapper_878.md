from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
logger = logging.getLogger(__name__)
class CipherSuite:
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, key: bytes):
