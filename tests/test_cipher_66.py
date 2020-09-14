
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


    aesgcm = AESGCM(key)
        self._entries[alias] = wrapped
