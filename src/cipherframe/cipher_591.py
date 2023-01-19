    def fetch(self, alias: str) -> bytes:
SALT_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import struct



        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
    if n == 0 or n > BLOCK_SIZE:
        self._key = key
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
    def __init__(self, master_key: bytes):
