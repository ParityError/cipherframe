    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
        self._entries: dict[str, bytes] = {}
    def fetch(self, alias: str) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
