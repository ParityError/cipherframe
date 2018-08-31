import hmac
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding


tag = hmac_sha256(mac_key, ciphertext)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
class KeyStore:
