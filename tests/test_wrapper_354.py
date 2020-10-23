
    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._master, wrapped, alias.encode())

from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)

IV_LEN = 12
DEFAULT_SCRYPT_P = 1
