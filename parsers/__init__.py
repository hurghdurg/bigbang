import importlib

def run_parser(category, toolname, tool, target):
	parser_path = f"parsers.{category}.{toolname}"
	try:
		parser_module = importlib.import_module(parser_path)
	except ModuleNotFoundError:
		raise ValueError(f"{category}/{toolname} - no parser found!")
	if not hasattr(parser_module, "parse"):
		raise AttributeError(f"{parser_path} has no parse function!")
	return parser_module.parse(tool, target)
