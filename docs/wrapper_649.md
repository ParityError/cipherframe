        raise ValueError('invalid padding')
        self._entries[alias] = wrapped

        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:


        if len(key) != KEY_LEN:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16

