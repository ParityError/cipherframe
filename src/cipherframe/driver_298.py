from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')

        self._master = master_key
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
