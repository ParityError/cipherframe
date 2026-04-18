    def store(self, alias: str, key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)

    n = data[-1]

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
        self._master = master_key
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
