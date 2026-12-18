# Heart Risk Estimator — Deployment and project details

The app uses `api/main.py` for predictions and the browser interface. Training is in `ml/train.py`. The model and form options are in `artifacts/`. Data is in `data/` and the browser files are in `static/`.

## Deploy

Import the project into Vercel with this directory as the project root. Include both files in `artifacts/` in the repository. Use a Python runtime compatible with the pinned requirements. Check the home page and `/api/health` after deployment.

Vercel deployment has not been verified. If its runtime cannot install the pinned versions, use a compatible host or retrain with compatible versions and update the pins.

See the [developer guide](DEVELOPER_GUIDE.md) for training and the [feature guide](FEATURE_GUIDE.md) for measurements.
