DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from hashlib import sha256, sha512, blake2b
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
