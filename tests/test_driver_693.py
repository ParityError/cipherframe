        self.store(alias, new_key)

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
