
from hashlib import sha256, sha512, blake2b

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
with self._lock:
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
