.PHONY: install lint test run eval

install:
	pip install -r requirements.txt

lint:
	python -m compileall llm_auto_drafter_mvp

test:
	python -m pytest

run:
	uvicorn llm_auto_drafter_mvp.app.main:app --reload

eval:
	./scripts/evaluate.py evaluation/scenarios/pilot.json
