    actual = hmac_sha256(key, payload)
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest

DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        wrapped = self._entries[alias]
    return data + bytes([n]) * n
