    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        raise ValueError('invalid padding')

import hashlib
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')




    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)

nonce = token_bytes(IV_LEN)
