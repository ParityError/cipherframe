        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
class KeyStore:

