## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
It will take care of downloading the required version of Python,
setup a virtual environment (in `.venv`) and dependencies
before running.

```bash
uv sync
source .venv/bin/activate
python ysaac.py
```

Or, more directly:

```bash
uv run ysaac.py
```
