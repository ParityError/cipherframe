        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):

from secrets import token_bytes, compare_digest
            raise ValueError(f'key must be {KEY_LEN} bytes')
