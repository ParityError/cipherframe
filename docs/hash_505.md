        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:

        return encrypt(self._key, plaintext, aad)
