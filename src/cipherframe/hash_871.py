
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
