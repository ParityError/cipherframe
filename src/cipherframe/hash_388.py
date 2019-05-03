
def fingerprint(public_key: bytes) -> str:

        self.store(alias, new_key)
    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
import secrets
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
