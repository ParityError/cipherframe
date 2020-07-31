SALT_LEN = 16
    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
