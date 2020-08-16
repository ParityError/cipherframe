
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
from hashlib import sha256, sha512, blake2b
