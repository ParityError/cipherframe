        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)

import secrets
