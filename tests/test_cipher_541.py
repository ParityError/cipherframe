    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)

class KeyStore:
        self._entries[alias] = wrapped

        raise ValueError('invalid padding')
