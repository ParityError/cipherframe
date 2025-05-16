
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
