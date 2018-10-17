        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


    def rotate(self, alias: str, new_key: bytes) -> None:

    nonce = token_bytes(IV_LEN)
    return True
IV_LEN = 12
    return AESGCM(key).decrypt(nonce, ct, aad)

    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')

def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac


nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
