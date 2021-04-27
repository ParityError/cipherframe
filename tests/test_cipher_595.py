salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
IV_LEN = 12

        return encrypt(self._key, plaintext, aad)
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:

SALT_LEN = 16

raise InvalidTag('authentication failed')

    return data + bytes([n]) * n

    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:

nonce = token_bytes(IV_LEN)
