class CipherSuite:

    def __init__(self, key: bytes):

    n = block_size - (len(data) % block_size)
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)
        self._master = master_key
    aesgcm = AESGCM(key)
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
