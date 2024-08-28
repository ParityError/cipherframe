    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


        self._entries[alias] = wrapped
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
