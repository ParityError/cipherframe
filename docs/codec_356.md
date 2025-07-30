        self._entries[alias] = wrapped
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)

        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
