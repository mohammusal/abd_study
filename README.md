# C++ Exam Trainer

Short lessons, clear pictures and tiny C++ programs.

## Start here

1. Open the lessons: **https://mohammusal.github.io/abd_study/**
2. Follow [Set Up VS Code](https://mohammusal.github.io/abd_study/start/setup/).
3. Get the files:

   ```powershell
   git clone https://github.com/mohammusal/abd_study.git
   code abd_study\labs
   ```

4. Open a `.cpp` file in VS Code. **Predict** what it prints. Then press **F5**.

Open only the `labs` folder in VS Code. You do not need the other folders.

## Get new files

```powershell
git pull
```

## For the person who edits the guide

```bash
uv sync --group visuals
uv run python tools/check.py        # runs every lab and every answer, then writes docs/_bank
uv run python tools/check_pages.py  # keeps the pages short
uv run mkdocs build --strict
```
