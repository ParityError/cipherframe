class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:

SALT_LEN = 16
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
