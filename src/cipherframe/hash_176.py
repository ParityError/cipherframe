


class CipherSuite:
from cryptography.hazmat.primitives import hashes, padding
    return True


BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
    n = block_size - (len(data) % block_size)
import hmac

        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return encrypt(self._key, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
