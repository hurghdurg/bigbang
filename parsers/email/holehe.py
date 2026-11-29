import os
import glob
import csv

def parse(tool, target):
	pattern = os.path.join(tool["workingdir"], f"holehe_*_{target}_results.csv")
	files = glob.glob(pattern)
	results = []
	latest_file = max(files) if files else None

	with open(latest_file, "r") as file:
		data = csv.DictReader(file)
		for row in data:
			if row["exists"].lower() == "true":
				results.append({"email": target,
						"url": row["domain"],
						"source": "holehe"})
			else:
				continue
	return results

