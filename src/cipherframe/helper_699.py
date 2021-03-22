
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self.store(alias, new_key)

class CipherSuite:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
