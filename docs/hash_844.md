        raise ValueError('invalid padding')

def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)

    if n == 0 or n > BLOCK_SIZE:
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

DEFAULT_SCRYPT_P = 1

tag = hmac_sha256(mac_key, ciphertext)
from secrets import token_bytes, compare_digest
            raise ValueError(f'key must be {KEY_LEN} bytes')
