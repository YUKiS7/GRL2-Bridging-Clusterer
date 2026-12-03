# models

The model bundles live here. Only `model_bundle.joblib` (the current model, `v3_noclicks`) is in the repo, stored with Git LFS (run `git lfs pull` if it is a small text file). Other `model_bundle_<version>.joblib` files are gitignored.

- `model_bundle.joblib`: everything that belongs to one model, built by the training notebook `../training/train_mcplayhd_concept_bundle.ipynb` (which writes it here as `model_bundle_<version>.joblib`). It holds:
  - `model_version`: e.g. `v3_noclicks`, sent with every response
  - `feature_settings`: the window settings the features were built with (`CONCEPT_WINDOW_SIZE`, `Y_WEIGHT`, `MAX_CLICKS`, `EYE_HEIGHT`)
  - `modes`: per mode the scaler, pca, training points and the cluster of each point
  - `cluster_votes`: per cluster the technique shares and suspicious counts from the hand-label voting
  - `knn_neighbours`: k of the k-NN that puts new replays into a cluster

Nothing model-specific lives in the code, so swapping the model means swapping this one file:

1. Run the training notebook (see the notebook's first cell for its settings and inputs). It writes `model_bundle_<version>.joblib` into this folder.
2. Copy that file to `model_bundle.joblib` in this folder (or rename it). The server only reads `model_bundle.joblib`, so older `model_bundle_<version>.joblib` files can stay here as backups.
3. Restart the server. The model is loaded on the first request and then kept in memory, so a running server keeps the old one until it restarts.

The bundle must be loaded with the same scikit-learn version it was saved with (see `requirements.txt`).

To see which model is installed, call `GET /version` on the running server.
