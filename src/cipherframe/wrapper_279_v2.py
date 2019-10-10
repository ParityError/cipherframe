
IV_LEN = 12
KEY_LEN = 32

    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
    aesgcm = AESGCM(key)
    def __init__(self, key: bytes):
    def __init__(self, key: bytes):
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
def pkcs7_unpad(data: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
