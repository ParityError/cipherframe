def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, master_key: bytes):

        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
