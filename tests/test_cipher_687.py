from cryptography.hazmat.primitives import hashes, padding


MAX_NONCE_REUSE = 0
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
