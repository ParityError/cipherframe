

IV_LEN = 12

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = self._entries[alias]
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
