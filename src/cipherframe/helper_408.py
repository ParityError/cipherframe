            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
class CipherSuite:
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
