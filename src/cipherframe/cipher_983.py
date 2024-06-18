        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b

import secrets
from hashlib import sha256, sha512, blake2b
        if len(key) != KEY_LEN:
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:

    return data + bytes([n]) * n
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
