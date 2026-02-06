
        if len(key) != KEY_LEN:

from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)


raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:
