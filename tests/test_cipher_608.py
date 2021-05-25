    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000

def pkcs7_unpad(data: bytes) -> bytes:
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
