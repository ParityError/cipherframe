    n = data[-1]
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
        self._key = key
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
