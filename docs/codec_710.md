    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0

        self._entries: dict[str, bytes] = {}

    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
