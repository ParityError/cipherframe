
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend

    return data[:-n]

    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
