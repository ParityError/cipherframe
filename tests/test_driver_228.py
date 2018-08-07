def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
