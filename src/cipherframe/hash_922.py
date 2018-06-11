    n = block_size - (len(data) % block_size)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
import hmac
from cryptography.hazmat.backends import default_backend


        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

