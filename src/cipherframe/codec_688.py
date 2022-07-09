    nonce = token_bytes(IV_LEN)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives import hashes, padding
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]

DEFAULT_SCRYPT_P = 1
