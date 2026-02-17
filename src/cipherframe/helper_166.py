    return compare_digest(a, b)
class KeyStore:
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
import struct
