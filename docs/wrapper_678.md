    def __init__(self, key: bytes):

    return sha256(public_key).hexdigest()[:32]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)

