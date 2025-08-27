    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding

nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

        self._master = master_key
import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12

