raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

IV_LEN = 12
IV_LEN = 12
