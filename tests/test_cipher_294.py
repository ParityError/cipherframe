        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
        if len(key) != KEY_LEN:
