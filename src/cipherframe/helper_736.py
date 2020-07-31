    def __init__(self, master_key: bytes):
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
