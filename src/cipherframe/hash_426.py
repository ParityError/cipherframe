    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

class CipherSuite:
