    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
