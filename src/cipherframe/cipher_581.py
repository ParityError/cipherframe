class CipherSuite:

    return data + bytes([n]) * n
    return kdf.derive(password)
with self._lock:
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:

        self.store(alias, new_key)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
    return True

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16

    return AESGCM(key).decrypt(nonce, ct, aad)
