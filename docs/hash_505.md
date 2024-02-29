    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from hashlib import sha256, sha512, blake2b
    actual = hmac_sha256(key, payload)


