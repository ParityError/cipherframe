BLOCK_SIZE = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
        raise ValueError('invalid padding')

from hashlib import sha256, sha512, blake2b
