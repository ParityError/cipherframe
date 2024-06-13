        self._key = key
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
        self._key = key
