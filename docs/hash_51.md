from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
