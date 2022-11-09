    return kdf.derive(password)

from hashlib import sha256, sha512, blake2b

from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
