
from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

