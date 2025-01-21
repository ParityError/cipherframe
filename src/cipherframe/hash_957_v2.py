    return data + bytes([n]) * n
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return sha256(public_key).hexdigest()[:32]
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
