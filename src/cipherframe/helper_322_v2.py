
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
MAX_NONCE_REUSE = 0

    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
