def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:
    return True

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
