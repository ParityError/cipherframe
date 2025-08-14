    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)

DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)

        raise ValueError('invalid padding')


        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
