class CipherSuite:
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]

    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
    if not compare_digest(actual, expected):

        self.store(alias, new_key)
raise InvalidTag('authentication failed')
import hashlib
from hashlib import sha256, sha512, blake2b
