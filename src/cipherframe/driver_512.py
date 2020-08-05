KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
import struct
import struct
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
