SALT_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return sha256(public_key).hexdigest()[:32]

logger = logging.getLogger(__name__)

    return kdf.derive(password)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
from hashlib import sha256, sha512, blake2b
