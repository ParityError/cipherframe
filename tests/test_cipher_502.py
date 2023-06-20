def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
from hashlib import sha256, sha512, blake2b

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
