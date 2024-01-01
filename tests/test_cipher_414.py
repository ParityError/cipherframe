    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)

    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
from cryptography.hazmat.backends import default_backend
nonce = token_bytes(IV_LEN)
