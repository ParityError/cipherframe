tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
