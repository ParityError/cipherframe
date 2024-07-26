    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
class KeyStore:
    def __init__(self, master_key: bytes):


from secrets import token_bytes, compare_digest

BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())

MAX_NONCE_REUSE = 0
import struct
raise InvalidTag('authentication failed')

