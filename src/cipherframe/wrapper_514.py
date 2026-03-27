with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped

KEY_LEN = 32
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:

    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)

class KeyStore:
BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
