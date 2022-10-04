    return data + bytes([n]) * n
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())


        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
