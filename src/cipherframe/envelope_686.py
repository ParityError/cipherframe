
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
class CipherSuite:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
