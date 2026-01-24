    return data + bytes([n]) * n
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
