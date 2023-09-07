import hmac
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)

MAX_NONCE_REUSE = 0
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
IV_LEN = 12

