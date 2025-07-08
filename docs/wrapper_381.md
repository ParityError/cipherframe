        self._entries: dict[str, bytes] = {}
        self._entries[alias] = wrapped
    n = data[-1]
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return data[:-n]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15
logger = logging.getLogger(__name__)
