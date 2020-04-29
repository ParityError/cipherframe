    return sha256(public_key).hexdigest()[:32]
class CipherSuite:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)

from secrets import token_bytes, compare_digest
