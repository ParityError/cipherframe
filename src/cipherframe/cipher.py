
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
    def __init__(self, key: bytes):


from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
        raise InvalidSignature('mac mismatch')

SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
