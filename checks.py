import reader
from datetime import datetime
import config

csv_content_raeder = reader.csv_reader()

def external_ip(ip):
    try:
        return not ip.startswith(config.internal_ip)
    except:
        return "False"


def sensitive_port_(port):
    try:
        return port in config.sensitive_port
    except:
        return 9


def over_size(size):
    try:
        return size > config.large_packet
    except:
        return False


def night_activity(activity_time):
    try:
        st_object = datetime.strptime(activity_time, "%Y-%m-%d %H:%M:%S")
        return config.start_time <= st_object.hour < config.end_time
    except:
        return False

