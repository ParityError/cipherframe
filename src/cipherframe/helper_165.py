    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32

class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return data + bytes([n]) * n
