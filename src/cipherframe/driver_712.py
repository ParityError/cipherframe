    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
import secrets
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
