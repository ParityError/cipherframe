            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
