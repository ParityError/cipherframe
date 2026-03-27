
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
