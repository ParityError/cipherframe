    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return kdf.derive(password)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return kdf.derive(password)


class CipherSuite:
    actual = hmac_sha256(key, payload)
import hashlib
        raise ValueError('invalid padding')

from cryptography.exceptions import InvalidTag, InvalidSignature
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
