from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True


with self._lock:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
