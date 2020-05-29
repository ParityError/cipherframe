    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
