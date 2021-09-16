    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16

class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16

    if n == 0 or n > BLOCK_SIZE:

