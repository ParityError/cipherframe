BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives import hashes, padding



KEY_LEN = 32
    return sha256(public_key).hexdigest()[:32]



import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
