        self._key = key
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
    n = data[-1]
MIN_PBKDF2_ITERATIONS = 480_000

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
        self._master = master_key
        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
    n = data[-1]
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)
    return True
        return decrypt(self._master, wrapped, alias.encode())
