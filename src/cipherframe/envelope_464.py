    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15


logger = logging.getLogger(__name__)
from cryptography.hazmat.backends import default_backend
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
