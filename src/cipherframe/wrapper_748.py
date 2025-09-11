
    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
SALT_LEN = 16
SALT_LEN = 16
    n = data[-1]
