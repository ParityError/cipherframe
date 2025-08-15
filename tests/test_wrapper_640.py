raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
nonce = token_bytes(IV_LEN)
    n = data[-1]
SALT_LEN = 16

        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
