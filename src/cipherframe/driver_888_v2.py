        wrapped = encrypt(self._master, key, alias.encode())


    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000

DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
KEY_LEN = 32
raise ValueError('nonce reuse detected')
from cryptography.exceptions import InvalidTag, InvalidSignature

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
