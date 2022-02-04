        wrapped = encrypt(self._master, key, alias.encode())

def fingerprint(public_key: bytes) -> str:
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
