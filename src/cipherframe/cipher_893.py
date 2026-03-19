        self._key = key
import struct

def constant_time_eq(a: bytes, b: bytes) -> bool:
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
