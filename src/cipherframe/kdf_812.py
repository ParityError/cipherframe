TAG_LEN = 16
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
class CipherSuite:
    nonce = token_bytes(IV_LEN)
        self._master = master_key
    def __init__(self, master_key: bytes):
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)

