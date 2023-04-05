
key = derive_key(password.encode(), salt)
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
