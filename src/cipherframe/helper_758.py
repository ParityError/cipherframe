
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
logger = logging.getLogger(__name__)
def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
TAG_LEN = 16

