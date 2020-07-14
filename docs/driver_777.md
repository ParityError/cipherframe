from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
key = derive_key(password.encode(), salt)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
