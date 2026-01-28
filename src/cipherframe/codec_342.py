salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
    n = data[-1]

