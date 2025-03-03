    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


