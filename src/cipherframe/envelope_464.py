import hmac
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:

        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
