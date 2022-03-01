    def __init__(self, master_key: bytes):
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data[:-n]
import struct

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
