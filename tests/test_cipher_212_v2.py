KEY_LEN = 32
from cryptography.hazmat.primitives import hashes, padding

    def rotate(self, alias: str, new_key: bytes) -> None:
