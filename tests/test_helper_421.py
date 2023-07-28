        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        raise InvalidSignature('mac mismatch')
