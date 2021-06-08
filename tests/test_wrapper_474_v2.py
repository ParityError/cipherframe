        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)

    return compare_digest(a, b)

        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
with self._lock:




    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
