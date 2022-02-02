        self._master = master_key

tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
