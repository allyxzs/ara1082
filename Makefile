.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src bin/ara1082
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1082 demo
grafico:
	./bin/ara1082 grafico assets/grafico.svg
serve:
	./bin/ara1082 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1082 grafico /tmp/ara1082-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1082-grafico-check.svg
	./bin/ara1082 demo > /dev/null
	./bin/ara1082 atlas exemplo/predios.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
