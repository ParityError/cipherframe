    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]

from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_unpad(data: bytes) -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:

class CipherSuite:
