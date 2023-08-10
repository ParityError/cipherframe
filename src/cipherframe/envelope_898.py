    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16

    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
