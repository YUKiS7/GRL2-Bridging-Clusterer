# GRL 2 – FastBuilder replay clustering

Clusters FastBuilder replays from the Minecraft server McPlayHD by how the player bridges, and labels the clusters with bridging techniques and how suspicious (cheat-like) they look. New replays are put into the nearest cluster with k-NN. The result is a classifier service delivered to McPlayHD.

## structure

- `notebooks/`: the research pipeline, in order
  - `00_what-am-i-doing`: early scratch notebook (kept as a record, doesn't run as is)
  - `01_sampling`: balanced sample of 10000 replays per mode from the 500k bulk replays
  - `02_preprocessing`: features per replay, exported as CSV
  - `03_data-analysis`: per-mode clustering (StandardScaler → PCA → k-means)
  - `04_cluster_labeling`: turns 1200+ hand-labeled replays into per-cluster technique shares and suspicious counts
  - `05_knn`: classifies a separate validation set of 10000 new replays
- `delivery/`: what McPlayHD gets: a FastAPI classifier service, the generated Java client, the trained model (via Git LFS) and a notebook to retrain it. See [`delivery/README.md`](delivery/README.md).
- `jupyter_docker/`, `docker-compose.yml`: the environment the notebooks run in

## run

The notebooks run in Docker:

```sh
docker compose up --build    # JupyterLab at http://localhost:8888
```

The replay data and hand labels (`data/`) are not in the repo, as they were provided privately by McPlayHD. The service in `delivery/` runs without them, see its README.
