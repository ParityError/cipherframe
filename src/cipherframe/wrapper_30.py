from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
