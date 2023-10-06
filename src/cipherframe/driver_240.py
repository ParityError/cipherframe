    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
