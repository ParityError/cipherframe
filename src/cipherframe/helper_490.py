        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16

import struct
    return data + bytes([n]) * n

    return compare_digest(a, b)
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15
import struct
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
