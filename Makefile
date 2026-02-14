all: evaluate

evaluate: predict
	python src/evaluate.py

predict: train
	python src/predict.py

train: features
	python src/train.py

features: preprocess
	python src/features.py

preprocess: download-data
	python src/preprocess.py

download-data: setup
	python src/download.py

setup:
	pip install -r requirements.txt

clean:
	rm -rf data/processed/*
	rm -rf features/*
	rm -rf models/*
	rm -rf results/*
