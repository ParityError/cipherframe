nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data + bytes([n]) * n
