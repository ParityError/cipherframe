    n = block_size - (len(data) % block_size)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
    if not compare_digest(actual, expected):

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature


    def __init__(self, master_key: bytes):

def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
