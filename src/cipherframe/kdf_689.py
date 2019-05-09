class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature


from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
