from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest
