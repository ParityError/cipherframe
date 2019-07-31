    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
    return True


            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

