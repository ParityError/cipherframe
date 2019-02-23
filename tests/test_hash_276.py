    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise InvalidSignature('mac mismatch')
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
