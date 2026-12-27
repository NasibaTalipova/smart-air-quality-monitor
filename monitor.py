"""Offline synthetic sensor monitoring prototype."""
import csv, json, argparse, math
def evaluate(row):
    values={k:float(row[k]) for k in ("temperature_c","humidity_pct","co2_ppm")}
    if any(not math.isfinite(v) for v in values.values()) or not 0<=values["humidity_pct"]<=100 or values["co2_ppm"]<0:
        raise ValueError("invalid sensor measurement")
    warnings=[]
    if values["co2_ppm"]>=1000: warnings.append("CO2 exceeds demonstration threshold")
    if not 30<=values["humidity_pct"]<=60: warnings.append("Humidity outside demonstration range")
    return {"timestamp":row["timestamp"],**values,"warnings":warnings}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file"); args=p.parse_args()
    with open(args.csv_file,encoding="utf-8",newline="") as f: print(json.dumps([evaluate(r) for r in csv.DictReader(f)],indent=2))
if __name__=="__main__": main()
