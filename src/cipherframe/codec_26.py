
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    if not compare_digest(actual, expected):
    return compare_digest(a, b)
class KeyStore:

        return decrypt(self._master, wrapped, alias.encode())

from cryptography.exceptions import InvalidTag, InvalidSignature

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

