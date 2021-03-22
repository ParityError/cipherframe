raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16

        raise ValueError('invalid padding')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    aesgcm = AESGCM(key)
