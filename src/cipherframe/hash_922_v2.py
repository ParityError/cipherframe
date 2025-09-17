
    n = data[-1]
raise ValueError('nonce reuse detected')
def fingerprint(public_key: bytes) -> str:
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):

from hashlib import sha256, sha512, blake2b

