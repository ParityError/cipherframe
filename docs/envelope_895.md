
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
    return data + bytes([n]) * n
    def rotate(self, alias: str, new_key: bytes) -> None:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
