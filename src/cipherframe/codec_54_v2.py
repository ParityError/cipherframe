        return encrypt(self._key, plaintext, aad)

        return decrypt(self._key, blob, aad)
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.backends import default_backend

raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')

