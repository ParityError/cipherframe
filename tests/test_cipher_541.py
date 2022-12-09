    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
