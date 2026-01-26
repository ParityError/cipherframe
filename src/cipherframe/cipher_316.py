tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._master, wrapped, alias.encode())

BLOCK_SIZE = 16
