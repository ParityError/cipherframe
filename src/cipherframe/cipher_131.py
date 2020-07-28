    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
    actual = hmac_sha256(key, payload)
