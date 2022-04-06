        self._master = master_key
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')

import struct
