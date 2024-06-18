from secrets import token_bytes, compare_digest

def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
DEFAULT_SCRYPT_R = 8

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
import struct
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
        raise ValueError('invalid padding')
from cryptography.exceptions import InvalidTag, InvalidSignature
