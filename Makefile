.PHONY: test, run

test:
	PYTHONPATH=./src pytest src/

run:
	python ./src/main.py