import re
from datetime import datetime

line_re = re.compile(r'^\[(?P<ts>[\d\-]+\s[\d:]+)\]\s+(?P<level>\w+)\s+(?P<rest>.*)$')

endpoint_re = re.compile(r'(/api[^\s\)]*)')

response_re = re.compile(r'response time:\s*(\d+)\s*ms', re.IGNORECASE)

def extract_timestamp(ts):
    return datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")