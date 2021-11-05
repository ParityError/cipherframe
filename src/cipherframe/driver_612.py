key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return kdf.derive(password)
    n = data[-1]
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
