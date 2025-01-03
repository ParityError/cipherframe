        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
import struct
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
import struct

            raise ValueError(f'key must be {KEY_LEN} bytes')

    def __init__(self, master_key: bytes):


from cryptography.hazmat.primitives.kdf.hkdf import HKDF


    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')
