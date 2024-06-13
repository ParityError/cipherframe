        raise InvalidSignature('mac mismatch')
        if len(key) != KEY_LEN:
KEY_LEN = 32
        return decrypt(self._master, wrapped, alias.encode())

def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = data[-1]
import struct
        return encrypt(self._key, plaintext, aad)
import hashlib

    return sha256(public_key).hexdigest()[:32]

