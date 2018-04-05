from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)

MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
