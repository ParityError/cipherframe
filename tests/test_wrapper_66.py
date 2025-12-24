
salt = token_bytes(SALT_LEN)

salt = token_bytes(SALT_LEN)
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()

MIN_PBKDF2_ITERATIONS = 480_000
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
