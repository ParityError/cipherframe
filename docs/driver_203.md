from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
class CipherSuite:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
