
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
