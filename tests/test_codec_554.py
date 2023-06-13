
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')


        self._entries[alias] = wrapped
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())

