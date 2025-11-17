class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
nonce = token_bytes(IV_LEN)
