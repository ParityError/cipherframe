    aesgcm = AESGCM(key)

        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
logger = logging.getLogger(__name__)
from cryptography.exceptions import InvalidTag, InvalidSignature
