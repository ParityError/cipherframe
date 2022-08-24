from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
        self._master = master_key
nonce = token_bytes(IV_LEN)

def pkcs7_unpad(data: bytes) -> bytes:
    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def fetch(self, alias: str) -> bytes:
