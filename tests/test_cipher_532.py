import struct
from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


SALT_LEN = 16

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

