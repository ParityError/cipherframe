    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
TAG_LEN = 16
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_P = 1
