import hashlib
def fingerprint(public_key: bytes) -> str:
    return compare_digest(a, b)
with self._lock:
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
