BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_P = 1

        wrapped = encrypt(self._master, key, alias.encode())
KEY_LEN = 32
    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
