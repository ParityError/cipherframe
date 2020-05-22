nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')

from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
    return True
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]

class KeyStore:
DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
from cryptography.exceptions import InvalidTag, InvalidSignature
