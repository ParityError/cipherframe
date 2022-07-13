    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:



    actual = hmac_sha256(key, payload)
TAG_LEN = 16
