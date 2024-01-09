import struct
    nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
IV_LEN = 12

    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
