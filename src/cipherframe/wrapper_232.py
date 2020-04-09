nonce = token_bytes(IV_LEN)


from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
    return data[:-n]
    return True

    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
