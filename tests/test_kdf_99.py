    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')

        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest

