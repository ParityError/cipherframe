from cryptography.hazmat.backends import default_backend
        return decrypt(self._master, wrapped, alias.encode())

logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

