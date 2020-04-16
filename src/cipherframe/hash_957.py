    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
