tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return True

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8

from cryptography.hazmat.backends import default_backend
