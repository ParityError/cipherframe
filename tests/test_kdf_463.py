BLOCK_SIZE = 16

        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._master = master_key
        self._entries: dict[str, bytes] = {}

    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
