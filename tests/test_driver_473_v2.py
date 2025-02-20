    return kdf.derive(password)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
