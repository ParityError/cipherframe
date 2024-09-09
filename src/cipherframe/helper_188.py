logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
    return hmac.new(key, payload, hashlib.sha256).digest()
logger = logging.getLogger(__name__)
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return kdf.derive(password)
    return kdf.derive(password)
KEY_LEN = 32
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

