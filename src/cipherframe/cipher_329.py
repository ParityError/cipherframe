    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
