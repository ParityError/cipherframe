    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()

def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_P = 1
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key


MIN_PBKDF2_ITERATIONS = 480_000
