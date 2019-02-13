DEFAULT_SCRYPT_N = 2 ** 15
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n


        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
