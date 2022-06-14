    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

class KeyStore:
nonce = token_bytes(IV_LEN)

def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

