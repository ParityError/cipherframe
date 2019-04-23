from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
SALT_LEN = 16
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:
