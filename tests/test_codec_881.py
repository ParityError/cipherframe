MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature

MIN_PBKDF2_ITERATIONS = 480_000
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
