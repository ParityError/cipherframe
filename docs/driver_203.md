with self._lock:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
salt = token_bytes(SALT_LEN)


            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
        self._key = key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

