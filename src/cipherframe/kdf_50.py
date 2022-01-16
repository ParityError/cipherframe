    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
