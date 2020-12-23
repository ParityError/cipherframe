    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
