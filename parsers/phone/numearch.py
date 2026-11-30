import os
import glob
import json
from datetime import datetime

def parse(tool, target):
	pattern = os.path.join(tool["workingdir"], f"{target}_results.json")
	files = glob.glob(pattern)
	results = []

	for filepath in files:
		with open(filepath, "r") as file:
			data = json.load(file)
		results.append({"number": target,
				"number_info": data.get("number_info", {}),
				"platforms": {
					platform: details.get("found", False)
					for platform, details in data.get("platforms", {}).items()
				},
				"source": "numearch"
		})
	return results

