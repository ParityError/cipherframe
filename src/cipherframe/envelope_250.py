    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
