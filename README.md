class CipherSuite:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
SALT_LEN = 16
import hmac
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
