
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')

nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
        return encrypt(self._key, plaintext, aad)
