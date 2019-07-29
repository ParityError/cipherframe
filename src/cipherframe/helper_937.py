raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1

            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
