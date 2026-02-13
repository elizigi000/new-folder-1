import analyzer
import reader
import config
import json
import checks


csv_source_reader = reader.csv_reader()
suspicious_type_list = analyzer.suspicious_types(csv_source_reader)

def report_log(csv_reader,low_risk):
    dict_report = {
        "data_type":"suspicious ip address","log":csv_reader,"summary":[{
            "ip numbers scanning":len(csv_reader) -1, "high-level suspicious":len(analyzer.mini_two_suspicious(low_risk))
        }]}
    try:
        with open(config.json_report,mode="w",encoding="utf-8") as f1:
            json.dump(dict_report,f1,indent=4, ensure_ascii=False)
            print("successful writing")

    except Exception as e:
        return e

report_log(csv_source_reader,suspicious_type_list)