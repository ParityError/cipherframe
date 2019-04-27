def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

TAG_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
