    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]



    def __init__(self, master_key: bytes):
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct

MIN_PBKDF2_ITERATIONS = 480_000
