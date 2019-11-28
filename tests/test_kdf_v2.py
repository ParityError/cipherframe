raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')

BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
    if n == 0 or n > BLOCK_SIZE:
        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)
    n = data[-1]
    return sha256(public_key).hexdigest()[:32]
import struct
