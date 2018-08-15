from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
salt = token_bytes(SALT_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
SALT_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
nonce = token_bytes(IV_LEN)

