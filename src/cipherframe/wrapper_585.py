from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
