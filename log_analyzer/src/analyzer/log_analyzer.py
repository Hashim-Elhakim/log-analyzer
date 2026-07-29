import re
from collections import Counter

def parse_line(line):
    """Extract timestamp, level, and message from a log line."""
    # Fixed: Combined the regular expression into a single line to prevent SyntaxError
    pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+\[(\w+)\]\s+(.*)"
    
    match = re.match(pattern, line)
    if match:
        return {
            "timestamp": match.group(1),
            "level": match.group(2),
            "message": match.group(3)
        }
    return None

def analyze_logs(logs, keywords):
    parsed = []
    for line in logs:
        entry = parse_line(line)
        if entry:
            parsed.append(entry)
            
    levels = Counter([e["level"] for e in parsed])
    messages = Counter([e["message"] for e in parsed])
    slow_ops = [e["message"] for e in parsed if "ms" in e["message"]]
    
    keyword_hits = {
        kw: [e for e in parsed if kw.lower() in e["message"].lower()] 
        for kw in keywords
    }
    
    return {
        "total_lines": len(parsed),
        "levels": dict(levels),
        "top_message": messages.most_common(1)[0][0] if messages else None,
        "slow_operations": slow_ops,
        "first_timestamp": parsed[0]["timestamp"] if parsed else None,
        "last_timestamp": parsed[-1]["timestamp"] if parsed else None,
        "keyword_hits": {k: len(v) for k, v in keyword_hits.items()}
    }
