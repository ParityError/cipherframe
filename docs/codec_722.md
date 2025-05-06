
DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest
logger = logging.getLogger(__name__)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8

    return data + bytes([n]) * n
