
logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)

    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
    return kdf.derive(password)
