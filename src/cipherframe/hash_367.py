
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
key = derive_key(password.encode(), salt)

from cryptography.exceptions import InvalidTag, InvalidSignature

import secrets

KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)

