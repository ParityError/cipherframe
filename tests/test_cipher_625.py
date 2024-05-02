from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def fingerprint(public_key: bytes) -> str:
    def __init__(self, key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:

    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_unpad(data: bytes) -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
