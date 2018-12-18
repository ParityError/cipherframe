
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise InvalidTag('authentication failed')

    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
