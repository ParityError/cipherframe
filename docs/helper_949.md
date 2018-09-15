
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return True

MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)
