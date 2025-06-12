    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
