    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)

        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest
    n = data[-1]
class CipherSuite:
SALT_LEN = 16
    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
