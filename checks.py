import reader
from datetime import datetime
import config

csv_content_raeder = reader.csv_reader()

def external_ip(ip):
    try:
        return not ip.startswith(config.internal_ip)
    except Exception:
        return "False"


def sensitive_port_(port):
    try:
        return port in config.sensitive_port
    except Exception:
        return 9


def over_size(size):
    try:
        return size > config.large_packet
    except Exception:
        return False


def night_activity(activity_time):
    try:
        st_object = datetime.strptime(activity_time, "%Y-%m-%d %H:%M:%S")
        return 0 <= st_object.hour < 6
    except Exception:
        return False

