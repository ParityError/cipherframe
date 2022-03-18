    return True
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_P = 1
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

