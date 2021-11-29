        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data[:-n]
