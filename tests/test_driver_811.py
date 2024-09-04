    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
