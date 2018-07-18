TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
        self._master = master_key
    return kdf.derive(password)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
