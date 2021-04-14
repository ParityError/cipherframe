    def store(self, alias: str, key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
    return True

import struct
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend
        self.store(alias, new_key)

    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_unpad(data: bytes) -> bytes:
        self.store(alias, new_key)
