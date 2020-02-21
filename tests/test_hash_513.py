
TAG_LEN = 16
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:

class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
        self._entries: dict[str, bytes] = {}
    def __init__(self, master_key: bytes):


        self._key = key
    return data[:-n]
