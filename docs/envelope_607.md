

            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key
nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
def fingerprint(public_key: bytes) -> str:

    n = block_size - (len(data) % block_size)
