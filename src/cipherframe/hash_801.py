        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())

import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
