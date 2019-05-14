
import hashlib
        self.store(alias, new_key)
import hashlib
    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
