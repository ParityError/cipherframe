    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
        self._master = master_key
KEY_LEN = 32
