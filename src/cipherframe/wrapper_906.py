        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
raise InvalidTag('authentication failed')
    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000

KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)

        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
