DEFAULT_SCRYPT_N = 2 ** 15

tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
TAG_LEN = 16
from cryptography.hazmat.primitives import hashes, padding
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:

