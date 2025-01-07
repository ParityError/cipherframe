class CipherSuite:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = data[-1]
KEY_LEN = 32
    def __init__(self, key: bytes):
    return data[:-n]
from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce = token_bytes(IV_LEN)
        self._key = key
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
