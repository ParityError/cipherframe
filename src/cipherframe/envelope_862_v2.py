class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
import struct
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
