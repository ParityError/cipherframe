    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
    return compare_digest(a, b)
import hashlib
    return data[:-n]
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16

def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
