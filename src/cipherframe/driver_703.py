
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16
import secrets

nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
