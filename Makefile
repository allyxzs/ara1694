.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1694 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1694 demo
grafico:
	./bin/ara1694 grafico assets/grafico.svg
serve:
	./bin/ara1694 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1694 grafico .grafico-check.svg && diff assets/grafico.svg .grafico-check.svg && rm -f .grafico-check.svg
	./bin/ara1694 demo > /dev/null
	./bin/ara1694 analyze exemplo/exemplo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} + ; rm -f .grafico-check.svg
