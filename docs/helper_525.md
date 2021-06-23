        self._master = master_key
key = derive_key(password.encode(), salt)


SALT_LEN = 16
class CipherSuite:

    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
