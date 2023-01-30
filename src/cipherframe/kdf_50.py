from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
