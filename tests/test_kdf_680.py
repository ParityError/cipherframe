    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding

