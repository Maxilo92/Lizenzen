from numpy import random
from time import time


def generate_license(seed: int):
    """Generate a license consisting of 4 body chunks and a checksum chunk.

    Each chunk is `CHUNK_LENGTH` hex characters. The checksum is derived from
    the hex sum of the body chunks.
    """
    VALID_HEX_CHARS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F"]

    chunks = []
    CHUNK_LENGTH = 5
    CHUNK_COUNT = 5

    random.seed(seed)
    for _ in range(CHUNK_COUNT - 1):
        chunk = ""
        for _ in range(CHUNK_LENGTH):
            chunk += random.choice(VALID_HEX_CHARS)
        chunks.append(chunk)

    total = 0
    for chunk in chunks:
        total += int(chunk, 16)

    sumHex = format(total, "X").upper()
    checkSum = sumHex[1:CHUNK_LENGTH + 1]

    chunks.append(checkSum)
    return chunks


def disp_license(lizenz):
    print("-".join(lizenz))


def split_groups(s: str):
    """
    Split a dashed license string into groups.

    :param s: license string like "xxxxx-xxxxx-xxxxx-xxxxx-xxxxx"
    :type s: str
    :return: list of single-element group lists, e.g. [["abcde"], ["12345"]]
    :rtype: list[list[str]]
    """
    return [[part] for part in s.split("-") if part != ""]


def verify_license(lizenz: str) -> bool:
    """
    Verify a license string or list of groups.

    Accepts either a dashed string or a list (of strings or single-element lists).
    """
    # normalize input (string -> groups) and validate per-character
    if isinstance(lizenz, str):
        lizenz_groups = split_groups(lizenz)
    elif isinstance(lizenz, list):
        if all(isinstance(g, list) for g in lizenz):
            lizenz_groups = lizenz
        else:
            lizenz_groups = [[g] for g in lizenz]
    else:
        return False

    VALID_HEX_CHARS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F"]
    total = 0

    # basic format validation
    if not isinstance(lizenz_groups, list) or len(lizenz_groups) < 5:
        return False

    # validate characters in each group (check each hex digit)
    for group in lizenz_groups:
        if not isinstance(group, list) or len(group) == 0:
            return False
        part = str(group[0]).upper()
        if any(ch not in VALID_HEX_CHARS for ch in part):
            return False

    # compute checksum from first 4 groups
    body = lizenz_groups[0:4]
    checkSum = lizenz_groups[4][0].upper()

    # determine chunk length from first body chunk
    chunk_len = len(body[0][0])

    for chunk in body:
        total += int(chunk[0], 16)

    sumHex = format(total, "X").upper()
    if len(sumHex) < chunk_len + 1:
        sumHex = sumHex.zfill(chunk_len + 1)

    expected = sumHex[1:1 + chunk_len]
    return expected == checkSum


if __name__ == "__main__":
    disp_license(generate_license(187))