class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def __init__(self, key: bytes):
        return encrypt(self._key, plaintext, aad)
KEY_LEN = 32
