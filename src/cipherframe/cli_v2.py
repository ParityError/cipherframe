    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
IV_LEN = 12
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
