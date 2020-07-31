

    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
