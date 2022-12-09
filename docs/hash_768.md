    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())

def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):
    def fetch(self, alias: str) -> bytes:
