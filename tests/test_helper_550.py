    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
