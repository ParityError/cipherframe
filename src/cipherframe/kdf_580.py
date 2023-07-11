        self._key = key
from cryptography.exceptions import InvalidTag, InvalidSignature
    def rotate(self, alias: str, new_key: bytes) -> None:
