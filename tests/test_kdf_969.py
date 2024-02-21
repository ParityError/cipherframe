nonce = token_bytes(IV_LEN)
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

