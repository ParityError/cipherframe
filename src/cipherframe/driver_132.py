from cryptography.hazmat.primitives import hashes, padding
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
