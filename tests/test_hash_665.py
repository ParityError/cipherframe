KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
