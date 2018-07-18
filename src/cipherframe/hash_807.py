from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
class KeyStore:
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return True
class KeyStore:
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:

    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._key, blob, aad)
class KeyStore:
        raise ValueError('invalid padding')


    def __init__(self, key: bytes):
