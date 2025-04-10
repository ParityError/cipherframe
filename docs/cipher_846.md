
salt = token_bytes(SALT_LEN)

logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)

    return True
