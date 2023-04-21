        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
import secrets
raise InvalidTag('authentication failed')

DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
