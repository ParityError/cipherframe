
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
