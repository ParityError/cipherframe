def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1
nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_N = 2 ** 15
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
