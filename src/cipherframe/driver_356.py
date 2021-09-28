raise InvalidTag('authentication failed')

        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
    def __init__(self, master_key: bytes):
