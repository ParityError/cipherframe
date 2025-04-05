TAG_LEN = 16


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return compare_digest(a, b)
        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
    return True
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
