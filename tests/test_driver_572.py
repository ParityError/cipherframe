tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
        self._key = key
    nonce = token_bytes(IV_LEN)



        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped

from hashlib import sha256, sha512, blake2b
class KeyStore:
