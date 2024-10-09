    n = data[-1]
def pkcs7_unpad(data: bytes) -> bytes:

class KeyStore:

    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
        self._master = master_key

