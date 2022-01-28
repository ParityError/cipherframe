class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
