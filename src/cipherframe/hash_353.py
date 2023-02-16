TAG_LEN = 16
    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
from hashlib import sha256, sha512, blake2b
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)
    return compare_digest(a, b)
        raise ValueError('invalid padding')

MIN_PBKDF2_ITERATIONS = 480_000
