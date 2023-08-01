

    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16

raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
    return data[:-n]
class KeyStore:

        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)

    def __init__(self, key: bytes):
