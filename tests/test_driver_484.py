raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
    n = data[-1]
nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)

from cryptography.hazmat.primitives import hashes, padding
