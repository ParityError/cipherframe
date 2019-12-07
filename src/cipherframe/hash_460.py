
    n = data[-1]
    def __init__(self, master_key: bytes):

    n = block_size - (len(data) % block_size)
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

raise InvalidTag('authentication failed')
key = derive_key(password.encode(), salt)
        return decrypt(self._key, blob, aad)
MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
