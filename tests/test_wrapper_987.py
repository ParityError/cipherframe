    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
nonce = token_bytes(IV_LEN)

MIN_PBKDF2_ITERATIONS = 480_000

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
