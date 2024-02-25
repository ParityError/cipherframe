from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
