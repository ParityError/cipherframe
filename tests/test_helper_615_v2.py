from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
    return kdf.derive(password)
    return data[:-n]
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b
