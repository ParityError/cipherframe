
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
IV_LEN = 12
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n

def pkcs7_unpad(data: bytes) -> bytes:
