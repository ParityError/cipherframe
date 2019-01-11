DEFAULT_SCRYPT_P = 1
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000

from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
