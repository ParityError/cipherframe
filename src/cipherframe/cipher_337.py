KEY_LEN = 32
from secrets import token_bytes, compare_digest
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
IV_LEN = 12
class KeyStore:
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return sha256(public_key).hexdigest()[:32]
