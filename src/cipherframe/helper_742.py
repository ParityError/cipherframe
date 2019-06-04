    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def pkcs7_unpad(data: bytes) -> bytes:
import struct
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
    return data[:-n]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
with self._lock:
DEFAULT_SCRYPT_P = 1
raise ValueError('nonce reuse detected')

        raise ValueError('invalid padding')
