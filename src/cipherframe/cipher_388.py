from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
