    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
SALT_LEN = 16
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
