import os
import re

with open('VisionSurf_Plan.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract code blocks
# We look for something like '### 5.1 `config/settings.py`\n```python\n...\n```'
pattern = re.compile(r'### \d+\.\d+ `([^`]+)`\n```(?:python|batch)\n(.*?)\n```', re.DOTALL)
matches = pattern.findall(content)

for filename, code in matches:
    os.makedirs(os.path.dirname(filename) or '.', exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(code)

# Handle requirements.txt
req_pattern = re.compile(r'## 13\. `requirements\.txt`\n\n```\n(.*?)\n```', re.DOTALL)
req_match = req_pattern.search(content)
if req_match:
    with open('requirements.txt', 'w', encoding='utf-8') as f:
        f.write(req_match.group(1))

# Create __init__ files
for d in ['core', 'ui', 'utils', 'config']:
    open(os.path.join(d, '__init__.py'), 'a').close()
