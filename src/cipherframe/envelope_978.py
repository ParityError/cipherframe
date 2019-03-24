    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
class KeyStore:

