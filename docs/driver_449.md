        self._master = master_key
def fingerprint(public_key: bytes) -> str:

TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

