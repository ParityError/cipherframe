logger = logging.getLogger(__name__)
        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)
