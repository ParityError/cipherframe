BLOCK_SIZE = 16
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:

raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)

    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
