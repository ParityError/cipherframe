    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
