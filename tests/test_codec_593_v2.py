
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
import struct
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        return decrypt(self._master, wrapped, alias.encode())

logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):
import struct
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

