IV_LEN = 12
    def fetch(self, alias: str) -> bytes:

    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:


class CipherSuite:

key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
