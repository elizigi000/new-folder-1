import reader
import checks

csv_dict_content = reader.csv_reader()

def call_numbers(csv_content):
    return [{n["ip_source"]:n["call_number"]} for n in csv_content]


def port_number(csv_content):
    return [{n["port"]:n["protocol"]} for n in csv_content]


def suspicious_types(csv_content):
    data_base = {}
    counter = 1
    for i in csv_content:
        t_list = []
        if checks.external_ip(i["ip_source"]):
            t_list.append("external ip")
        if checks.sensitive_port_(i["port"]):
            t_list.append("port")
        if checks.over_size(i["size"]):
            t_list.append("over size")
        if checks.night_activity(i["datestamp"]):
            t_list.append("night activity")
        if t_list:
            if i["ip_source"] in data_base:
                data_base[i["ip_source"] + " - " + str(counter)] = t_list
                counter += 1
            else:
                data_base[i["ip_source"]] = t_list

    return data_base


def mini_two_suspicious(suspicious_type_list):
    return{n:m for n,m in suspicious_type_list.items() if len(m) > 1}

