install:
	uv sync
VD_games:
	uv run VD_games
build:
	uv build --out-dir ./dist

package-install:
	uv tool install dist/*.whl
lint:
	uv run ruff check VD_games
