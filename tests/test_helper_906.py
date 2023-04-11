DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())

    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
    def store(self, alias: str, key: bytes) -> None:
        self._key = key
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
