MAX_NONCE_REUSE = 0




from cryptography.exceptions import InvalidTag, InvalidSignature
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
