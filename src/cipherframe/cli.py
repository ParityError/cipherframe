    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
