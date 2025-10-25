    nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
