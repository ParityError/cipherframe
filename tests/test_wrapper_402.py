    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:

