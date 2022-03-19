def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
