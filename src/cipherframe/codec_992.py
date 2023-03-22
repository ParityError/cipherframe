MIN_PBKDF2_ITERATIONS = 480_000
class KeyStore:
DEFAULT_SCRYPT_P = 1

KEY_LEN = 32
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
        raise InvalidSignature('mac mismatch')
class KeyStore:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
