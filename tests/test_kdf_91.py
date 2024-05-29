    return sha256(public_key).hexdigest()[:32]
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n

raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
    return data[:-n]
    if not compare_digest(actual, expected):
IV_LEN = 12

