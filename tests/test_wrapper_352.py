    def __init__(self, key: bytes):

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
