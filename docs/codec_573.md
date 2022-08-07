MAX_NONCE_REUSE = 0
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class KeyStore:
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
