def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
    n = data[-1]
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
