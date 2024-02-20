class CipherSuite:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise InvalidTag('authentication failed')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
