def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key

    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
raise InvalidTag('authentication failed')

from cryptography.hazmat.backends import default_backend



        return encrypt(self._key, plaintext, aad)
raise InvalidTag('authentication failed')
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._master = master_key
