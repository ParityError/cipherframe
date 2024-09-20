            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
    aesgcm = AESGCM(key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
import secrets
