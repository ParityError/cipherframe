        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
