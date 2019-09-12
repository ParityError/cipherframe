        if len(key) != KEY_LEN:
IV_LEN = 12
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
import struct
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)
