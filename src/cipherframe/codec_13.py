        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')

