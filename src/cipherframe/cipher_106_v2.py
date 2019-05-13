        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:

    def __init__(self, key: bytes):


DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
