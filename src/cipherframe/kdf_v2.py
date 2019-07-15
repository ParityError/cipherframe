def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
import struct
class CipherSuite:
    actual = hmac_sha256(key, payload)
