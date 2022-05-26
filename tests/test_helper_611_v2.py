class KeyStore:
SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:

def pkcs7_unpad(data: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

DEFAULT_SCRYPT_P = 1
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
