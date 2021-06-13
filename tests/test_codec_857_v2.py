
        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
import secrets
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()

