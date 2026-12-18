# Heart Risk Estimator

An educational logistic regression web app. Educational project, not medical advice.

## Run locally

From the project directory, use Python 3.14.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn api.main:app --reload
```

Open http://127.0.0.1:8000. If the port is in use, append `--port 8001` and open http://127.0.0.1:8001.

The trained model is included. To retrain, run `python ml/train.py`. Keep scikit-learn versions identical when training and serving.

## Documentation

- [Developer guide](doc/DEVELOPER_GUIDE.md)
- [Plain-language feature guide](doc/FEATURE_GUIDE.md)
- [Deployment and project details](doc/README.md)

The project estimates the dataset's HeartDisease label. It is unsuitable for medical decisions.
