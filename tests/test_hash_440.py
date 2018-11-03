        raise ValueError('invalid padding')
import hmac
    return True
    return data + bytes([n]) * n

KEY_LEN = 32
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
import struct
import struct

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
