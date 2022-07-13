
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
