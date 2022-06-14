        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]


import hashlib
SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)

