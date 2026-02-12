import reader

csv_content_raeder = reader.csv_reader()

def external_ip(ip):
    try:
        return ip.startswith(config.internal_ip)
    except Exception as e:
        return f"Error: {e}"


def sensitive_port_(port):
    try:
        return port in config.sensitive_port
    except Exception as e:
        return f"Error: {e}"


def over_size(size):
    try:
        return size > config.large_packet
    except Exception as e:
        return f"Error: {e}"

def night_activity(activity_time):
    try:
        st_object = datetime.strptime(activity_time, "%Y-%m-%d %H:%M:%S")
        return 0 <= st_object.hour < 6
    except Exception as e:
        return f"Error: {e}"
