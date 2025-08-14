
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from hashlib import sha256, sha512, blake2b
    n = data[-1]
