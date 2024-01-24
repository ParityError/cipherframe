key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


    n = data[-1]
raise InvalidTag('authentication failed')
    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
import struct
        raise ValueError('invalid padding')
        self.store(alias, new_key)

