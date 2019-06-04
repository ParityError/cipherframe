from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
