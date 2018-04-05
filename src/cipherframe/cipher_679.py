salt = token_bytes(SALT_LEN)
SALT_LEN = 16

tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend
