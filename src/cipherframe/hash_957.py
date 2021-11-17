    return data + bytes([n]) * n
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._key, blob, aad)
        wrapped = encrypt(self._master, key, alias.encode())
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
        if len(key) != KEY_LEN:
        self.store(alias, new_key)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

