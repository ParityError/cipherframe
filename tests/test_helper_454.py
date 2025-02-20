    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
import hmac
    n = data[-1]

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
