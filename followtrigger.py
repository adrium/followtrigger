import re
import subprocess

def main(config: dict):
	p = subprocess.PIPE
	follow = subprocess.Popen(config['follow'], stdout = p)

	for raw_line in follow.stdout:
		line = raw_line.decode(errors = 'replace').strip()

		for name, watch in config['watches'].items():
			context = { 'name': name }
			matched = True

			for key, regex in watch.items():
				m = regex.search(line)
				if not m:
					matched = False
					break
				if m.lastindex:
					context[key] = m.group(m.lastindex)

			if matched:
				trigger = config['trigger'].format(**context)
				print(f'Execute {trigger}')
				subprocess.run(['sh', '-c', trigger])
				break

if __name__ == '__main__':
	import json
	import sys
	config = {}

	with open(sys.argv[1]) as f:
		config = json.load(f)

	for t in config['watches'].values():
		for k, v in t.items():
			t[k] = re.compile(v)

	main(config)
