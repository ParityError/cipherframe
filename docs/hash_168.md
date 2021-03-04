raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

TAG_LEN = 16

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data[:-n]
