def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.exceptions import InvalidTag, InvalidSignature
        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
        self._key = key
