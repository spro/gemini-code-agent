# Gemini Code Agent

Uses Gemini Flash 2.5 to read and write code in the directory - a poor man's Claude Code.

Example:

```
> uv run main.py "i think there's a bug in the calculator code, the '+' operator is being used first"
- Calling function: get_files_info({'directory': '.'})
- Calling function: get_file_content({'file_path': 'main.py'})
- Calling function: get_files_info({'directory': 'pkg'})
- Calling function: get_file_content({'file_path': 'pkg/calculator.py'})
- Calling function: write_file({'file_path': 'pkg/calculator.py', 'content': '# calculator.py\n\nclass Calculator:\n    def __init__(self): ...'})

I have updated the `pkg/calculator.py` file to correct the operator precedence. Now, multiplication and division will be evaluated before addition and subtraction.
```
