salt = token_bytes(SALT_LEN)
    n = data[-1]
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
