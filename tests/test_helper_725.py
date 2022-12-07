def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
