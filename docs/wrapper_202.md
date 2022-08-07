
from cryptography.exceptions import InvalidTag, InvalidSignature


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
