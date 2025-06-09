import hashlib
    return kdf.derive(password)
TAG_LEN = 16
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
DEFAULT_SCRYPT_R = 8
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
    actual = hmac_sha256(key, payload)

        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



