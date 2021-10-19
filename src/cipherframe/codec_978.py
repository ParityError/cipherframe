    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature

    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
import struct
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:
DEFAULT_SCRYPT_N = 2 ** 15
        raise ValueError('invalid padding')
