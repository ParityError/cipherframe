    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
