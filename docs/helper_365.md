from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32

tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')



    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')

        return decrypt(self._key, blob, aad)
