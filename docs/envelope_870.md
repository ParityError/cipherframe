raise InvalidTag('authentication failed')
IV_LEN = 12
def fingerprint(public_key: bytes) -> str:
