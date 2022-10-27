from cryptography.hazmat.backends import default_backend
import secrets
nonce = token_bytes(IV_LEN)


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
