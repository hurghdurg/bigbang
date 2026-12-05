import yaml
import json
import argparse
import subprocess
import os
from parsers import run_parser

print("bigbang - interface 4 multiple OSINT tools\n")

def load_config():
	with open("config/tools.yaml", "r") as file:
		config = yaml.safe_load(file)
	return config

def get_tools(config, category):
	selected_tools = {}

	for name, tool in config["tools"].items():
		if not tool["enabled"]:
			continue
		if category in tool["categories"]:
			selected_tool = tool.copy()
			selected_tool["arguments"] = tool["categories"][category]["arguments"]
			selected_tools[name] = selected_tool
	return selected_tools

def run_tool(category, target):
	tools = get_tools(config, category)

	results = []

	resultsfile = f"results/{target}_{category}_results.json"

	for name, tool in tools.items():
		print(f"{name} - {tool["command"]} {tool["arguments"]}")
		try:
			subprocess.run(tool["command"] + [arg.replace("{target}", target) for arg in tool["arguments"]], cwd=tool["workingdir"], capture_output=True, text=True)
		except FileNotFoundError:
			try:
				os.makedirs(tool["workingdir"], exist_ok=True)
			except Exception as e:
				print(f"something went wrong: {e}")
			subprocess.run(tool["command"] + [arg.replace("{target}", target) for arg in tool["arguments"]], cwd=tool["workingdir"], capture_output=True, text=True)
		result = run_parser(category, name, tool, target)
		results.extend(result)
	print("done!")
	if results:
		try:
			with open(resultsfile, "w") as file:
				json.dump(results, file, indent=4)
		except FileNotFoundError:
			try:
				os.makedirs("results/", exist_ok=True)
			except Exception as e:
				print(f"something went wrong: {e}")
			with open(resultsfile, "w") as file:
				json.dump(results, file, indent=4)
		print(f"done! file: {resultsfile}")
	else:
		print("no results!")
	return

config = load_config()

parser = argparse.ArgumentParser()

scanoptions = parser.add_mutually_exclusive_group()

scanoptions.add_argument("-u", "--username", help="search for usernames")
scanoptions.add_argument("-e", "--email", help="search for emails")
scanoptions.add_argument("-p", "--phone", help="search for phone numbers")
#scanoptions.add_argument("-i", "--ip", help="ip details")
#scanoptions.add_argument("-d", "--domain", help="domain details")

args = parser.parse_args()


if args.username is not None:
	run_tool("username", args.username)
elif args.email is not None:
	run_tool("email", args.email)
elif args.phone is not None:
	run_tool("phone", args.phone)
#elif args.ip is not None:
#	run_tool("ip", args.ip)
#elif args.domain is not None:
#	run_tool("domain", args.domain)
