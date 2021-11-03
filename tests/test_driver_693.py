from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
SALT_LEN = 16
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
