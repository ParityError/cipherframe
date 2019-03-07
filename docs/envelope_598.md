def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
