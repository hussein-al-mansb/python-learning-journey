# Python Learning Journey

A collection of hands-on Python exercises completed as part of an AI automation and agents learning path. The examples focus on practical IT and networking scenarios: devices, servers, ports, inventory and system information.

## Exercise index

| Folder | Topics |
| --- | --- |
| [`01-basics`](exercises/01-basics/) | Variables, types, input and formatted output |
| [`02-conditions`](exercises/02-conditions/) | Port availability and conditional statements |
| [`03-lists`](exercises/03-lists/) | List operations, indexing, pop, sorting, slicing |
| [`04-loops`](exercises/04-loops/) | for, while, range, continue and string filtering |
| [`05-dictionaries`](exercises/05-dictionaries/) | Dictionary access, updates and iteration |
| [`06-tuples`](exercises/06-tuples/) | Tuple indexing, length and immutability |
| [`07-sets`](exercises/07-sets/) | Set operations, uniqueness and comparisons |
| [`08-collections-practice`](exercises/08-collections-practice/) | Counting devices by status |
| [`09-functions`](exercises/09-functions/) | Function definitions, return values and default arguments |
| [`10-comprehensions`](exercises/10-comprehensions/) | List and dictionary comprehensions |
| [`11-file-handling`](exercises/11-file-handling/) | Reading, writing and appending files |
| [`12-json`](exercises/12-json/) | JSON serialization and deserialization |
| [`13-exception-handling`](exercises/13-exception-handling/) | try, except, else, finally and input retries |
| [`14-standard-library`](exercises/14-standard-library/) | math, random, datetime, time and os |
| [`15-oop`](exercises/15-oop/) | Classes, instances, methods, inheritance and super |
| [`16-custom-modules-and-packages`](exercises/16-custom-modules-and-packages/) | Custom imports and the requests package |

## How to run the exercises

Requires Python 3. Run one script at a time from a terminal or VS Code. For example:

```bash
python exercises/01-basics/01_variables_and_types.py
```

The custom-module example imports the third-party `requests` package. In an active project virtual environment, install it with:

```bash
python -m pip install requests
```

Then run `main.py` in `exercises/16-custom-modules-and-packages/`. Keep `network_tools.py` in that same directory.

## Notes on the learning exercises

- The exercises were separated from the original practice notebook, and the code is now active rather than commented out. Original variable, class and function names, letter case and programming logic were preserved. Spelling in displayed text was corrected; an extra digit after `print(s)` was removed with approval.
- In the tuple exercise, the final assignment intentionally demonstrates that tuples are immutable; it raises a TypeError.
- The list slicing example `devic[-1:-2]` returns an empty list with the default positive step.
- Several file and os examples refer to the original Windows paths (including the folder named `dawnloads`). Check or adapt those paths on your computer before running. The file-writing exercises can create or overwrite files; use a test directory and test files.
- These are individual learning exercises, not a single executable application. Input, random output and local file/environment availability affect their results.

## Capstone project

The IT Asset Management System is maintained separately as the final project for this stage.

## Author

Hussain Almanab — [GitHub](https://github.com/hussein-al-mansb)
