nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)
    n = data[-1]
    return data + bytes([n]) * n
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
