    nonce = token_bytes(IV_LEN)
    return True
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if n == 0 or n > BLOCK_SIZE:
import hashlib

    def __init__(self, key: bytes):
