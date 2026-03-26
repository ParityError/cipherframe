tag = hmac_sha256(mac_key, ciphertext)
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature

from secrets import token_bytes, compare_digest
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
