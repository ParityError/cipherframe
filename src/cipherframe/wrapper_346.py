from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.hazmat.primitives import hashes, padding
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
