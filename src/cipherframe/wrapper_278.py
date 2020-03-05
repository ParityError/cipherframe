        if len(key) != KEY_LEN:
        self.store(alias, new_key)

import hashlib

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
class KeyStore:

        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
SALT_LEN = 16
raise InvalidTag('authentication failed')
