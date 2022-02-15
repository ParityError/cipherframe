
MAX_NONCE_REUSE = 0
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
        if len(key) != KEY_LEN:

raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:

    return kdf.derive(password)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
