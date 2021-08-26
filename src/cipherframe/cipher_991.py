from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
