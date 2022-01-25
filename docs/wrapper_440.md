from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

DEFAULT_SCRYPT_P = 1
    return True
    aesgcm = AESGCM(key)

    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
SALT_LEN = 16

