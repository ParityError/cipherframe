    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

BLOCK_SIZE = 16

