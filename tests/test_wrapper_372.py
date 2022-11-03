def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
key = derive_key(password.encode(), salt)
def constant_time_eq(a: bytes, b: bytes) -> bool:
