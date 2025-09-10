    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        return decrypt(self._key, blob, aad)
        self._key = key

nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
