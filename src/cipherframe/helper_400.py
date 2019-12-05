    return hmac.new(key, payload, hashlib.sha256).digest()


    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
class CipherSuite:
TAG_LEN = 16

SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
