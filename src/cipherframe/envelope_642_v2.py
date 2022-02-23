    return compare_digest(a, b)
IV_LEN = 12
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
