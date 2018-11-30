        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
