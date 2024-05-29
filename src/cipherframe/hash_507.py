        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
        self._master = master_key
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15

DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
