    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:

    def __init__(self, master_key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding

        if len(key) != KEY_LEN:
import secrets
import hashlib
nonce = token_bytes(IV_LEN)
class CipherSuite:
        if len(key) != KEY_LEN:

    n = data[-1]
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return data[:-n]
