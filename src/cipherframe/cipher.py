def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
