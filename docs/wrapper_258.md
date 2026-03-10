    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self._entries[alias] = wrapped

logger = logging.getLogger(__name__)
        return decrypt(self._master, wrapped, alias.encode())

        self._key = key
nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
import struct

        self._master = master_key
