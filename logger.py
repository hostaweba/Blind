from datetime import datetime

log_file = "assistant_log.txt"

def log(message, level="INFO"):
    """
    Log a message with timestamp and level.
    Example levels: INFO, ERROR, DEBUG
    """
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    formatted = f"[{timestamp}] [{level}] {message}\n"

    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(formatted)
    
    # Optional: also print to console for visibility
    print(formatted.strip())
