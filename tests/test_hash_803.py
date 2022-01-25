KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature

class CipherSuite:
from secrets import token_bytes, compare_digest
        self._master = master_key
nonce = token_bytes(IV_LEN)
