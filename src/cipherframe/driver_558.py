    return hmac.new(key, payload, hashlib.sha256).digest()

    nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:

        self._master = master_key
    return data[:-n]


    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
