def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:
salt = token_bytes(SALT_LEN)

from secrets import token_bytes, compare_digest

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
