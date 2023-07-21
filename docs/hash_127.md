    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
class KeyStore:
