from .utils import line_re, endpoint_re, response_re, extract_timestamp

def parse_line(line):
    line = line.strip()
    if not line:
        return None

    m = line_re.match(line)
    if not m:
        return None

    ts = m.group("ts")
    level = m.group("level").upper()
    rest = m.group("rest")

    endpoint = None
    rt = None

    ep = endpoint_re.search(rest)
    if ep:
        endpoint = ep.group(1)

    rt_match = response_re.search(rest)
    if rt_match:
        rt = int(rt_match.group(1))

    return ts, level, endpoint, rt
