    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
