    def __init__(self, key: bytes):

    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

    n = block_size - (len(data) % block_size)

