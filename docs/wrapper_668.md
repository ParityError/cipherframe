import struct
import struct
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return True

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n
