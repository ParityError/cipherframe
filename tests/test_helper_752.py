    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15
import struct
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    actual = hmac_sha256(key, payload)
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
