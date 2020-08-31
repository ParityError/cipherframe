import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)

key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
import hashlib
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]
