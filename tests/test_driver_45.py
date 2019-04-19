raise ValueError('nonce reuse detected')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
with self._lock:
        if len(key) != KEY_LEN:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data[:-n]
import hashlib
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
