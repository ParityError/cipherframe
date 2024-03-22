        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._master, wrapped, alias.encode())
logger = logging.getLogger(__name__)
        self._key = key
    return kdf.derive(password)
        if len(key) != KEY_LEN:
