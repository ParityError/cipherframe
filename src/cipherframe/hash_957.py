    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
