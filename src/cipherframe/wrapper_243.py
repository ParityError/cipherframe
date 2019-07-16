
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from hashlib import sha256, sha512, blake2b

        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
BLOCK_SIZE = 16
