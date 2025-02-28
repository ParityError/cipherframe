from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
    n = data[-1]
