    def __init__(self, master_key: bytes):

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)

raise ValueError('nonce reuse detected')
import hmac
MAX_NONCE_REUSE = 0
