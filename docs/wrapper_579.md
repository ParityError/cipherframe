def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())

SALT_LEN = 16
    return data[:-n]

    aesgcm = AESGCM(key)


    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:

        self._key = key

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
