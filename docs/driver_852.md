from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.backends import default_backend
import secrets
    return sha256(public_key).hexdigest()[:32]

        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n

        raise InvalidSignature('mac mismatch')
