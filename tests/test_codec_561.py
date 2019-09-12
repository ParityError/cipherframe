

SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
import secrets
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
