import os
import glob
import json
from datetime import datetime

# ITS THE SAME FILE !!!!!!!!!!!!!!!!!

def parse(tool, target):
	datestr = datetime.now().strftime("_%m_%d_%Y")
	stupidvariable = f"{target}{datestr}_blackbird"
	pattern = os.path.join(tool["workingdir"], tool["outputdir"], f"{stupidvariable}", f"{stupidvariable}.json")
	files = glob.glob(pattern)
	results = []

	for filepath in files:
		with open(filepath, "r") as file:
			data = json.load(file)
		results.extend({"email": target,
				"url": entry["url"],
				"source": "blackbird"} for entry in data)
	return results

