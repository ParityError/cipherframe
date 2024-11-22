        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
