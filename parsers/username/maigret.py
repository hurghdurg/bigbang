import os
import glob

def parse(tool, target):
	pattern = os.path.join(tool["workingdir"], tool["outputdir"], f"report_{target}.txt")
	files = glob.glob(pattern)
	results = []

	for filepath in files:
		with open(filepath, 'r') as file:
			for line in file:
				line = line.strip()

				if line.startswith("http"):
					results.append({"username": target,
							"url": line,
							"source": "maigret"})
				else:
					continue
	return results

