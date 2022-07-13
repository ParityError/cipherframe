def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return compare_digest(a, b)
    actual = hmac_sha256(key, payload)
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class KeyStore:
TAG_LEN = 16

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
