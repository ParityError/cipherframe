def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
class KeyStore:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    def store(self, alias: str, key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
def constant_time_eq(a: bytes, b: bytes) -> bool:
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
logger = logging.getLogger(__name__)
