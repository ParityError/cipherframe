        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
import struct

        raise InvalidSignature('mac mismatch')

        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
