    if not compare_digest(actual, expected):
IV_LEN = 12
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return True
