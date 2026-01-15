


    return AESGCM(key).decrypt(nonce, ct, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]
    def __init__(self, key: bytes):

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
