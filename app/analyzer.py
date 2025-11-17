from collections import Counter, defaultdict
from datetime import datetime
from .parser import parse_line

def analyze_file(path):
    total_logs = 0
    counts = Counter()
    total_response_time = 0
    response_count = 0
    endpoint_hits = Counter()
    hourly = defaultdict(int)

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            total_logs += 1
            parsed = parse_line(line)
            if not parsed:
                continue

            ts, level, endpoint, rt = parsed

            counts[level] += 1

            try:
                hour = str(int(datetime.strptime(ts, "%Y-%m-%d %H:%M:%S").hour))
                hourly[hour] += 1
            except:
                pass

            if endpoint:
                endpoint_hits[endpoint] += 1

            if rt is not None:
                total_response_time += rt
                response_count += 1

    avg_rt = total_response_time / response_count if response_count else 0

    return {
        "totalLogs": total_logs,
        "infoCount": counts.get("INFO", 0),
        "warnCount": counts.get("WARN", 0),
        "errorCount": counts.get("ERROR", 0),
        "totalResponseTime": total_response_time,
        "responseCount": response_count,
        "endpointHits": dict(endpoint_hits),
        "hourlyTraffic": dict(hourly),
        "averageResponseTime": avg_rt
    }
