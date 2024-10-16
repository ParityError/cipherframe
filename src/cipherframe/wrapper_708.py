
    if n == 0 or n > BLOCK_SIZE:

MIN_PBKDF2_ITERATIONS = 480_000

    return data[:-n]
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
    return True
    return sha256(public_key).hexdigest()[:32]
class KeyStore:


