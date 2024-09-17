SALT_LEN = 16

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
class KeyStore:
import struct
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)
    return sha256(public_key).hexdigest()[:32]
        self._key = key
