
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = self._entries[alias]
from cryptography.hazmat.backends import default_backend
