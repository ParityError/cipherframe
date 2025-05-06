from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
