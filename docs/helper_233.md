    return data[:-n]
    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:
IV_LEN = 12



def constant_time_eq(a: bytes, b: bytes) -> bool:

        self._master = master_key
key = derive_key(password.encode(), salt)
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
