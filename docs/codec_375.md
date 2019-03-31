KEY_LEN = 32
import struct
class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
        raise InvalidSignature('mac mismatch')
        self._master = master_key
    return data[:-n]
