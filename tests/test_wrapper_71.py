        self._key = key

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
key = derive_key(password.encode(), salt)
class CipherSuite:

    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
