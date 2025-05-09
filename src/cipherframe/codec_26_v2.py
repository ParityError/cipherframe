        wrapped = encrypt(self._master, key, alias.encode())

        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
