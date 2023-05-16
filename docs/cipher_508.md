import hashlib
import hmac
        raise InvalidSignature('mac mismatch')
key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
