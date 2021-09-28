    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')
