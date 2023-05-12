def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
