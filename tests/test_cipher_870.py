MIN_PBKDF2_ITERATIONS = 480_000

DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def fingerprint(public_key: bytes) -> str:
import struct
DEFAULT_SCRYPT_P = 1

TAG_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
key = derive_key(password.encode(), salt)

    n = data[-1]
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
with self._lock:

