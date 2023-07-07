BLOCK_SIZE = 16
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b

    n = data[-1]
