
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)

    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

class CipherSuite:

        self._master = master_key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
