DEFAULT_SCRYPT_P = 1

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

salt = token_bytes(SALT_LEN)
        self._master = master_key
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
