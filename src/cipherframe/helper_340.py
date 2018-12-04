from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
salt = token_bytes(SALT_LEN)

import hashlib
