    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
with self._lock:
import hashlib
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
        self._entries: dict[str, bytes] = {}
class CipherSuite:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
