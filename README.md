# FastBuilder replay clustering

Clusters FastBuilder replays from the Minecraft server McPlayHD.net by how the player bridges, and labels the clusters with bridging techniques and how suspicious (cheat-like) they look. New replays are put into the nearest cluster with k-NN. The result is a classifier service delivered to McPlayHD.

## structure

- `uni/`: the project [report](uni/GRL2_report.pdf) and [presentation slides](uni/GRL2_slides.pdf)
- `notebooks/`: the research pipeline, in order
  - `00_what-am-i-doing`: early scratch notebook (kept as a record, doesn't run as is)
  - `01_sampling`: balanced sample of 10000 replays per mode from the 500k bulk replays
  - `02_preprocessing`: features per replay, exported as CSV
  - `03_data-analysis`: per-mode clustering (StandardScaler → PCA → k-means)
  - `04_cluster_labeling`: turns 1200+ hand-labeled replays into per-cluster technique shares and suspicious counts
  - `05_knn`: classifies a separate validation set of 10000 new replays
- `delivery/`: what stakeholder requested: a FastAPI classifier service, the generated Java client, the trained model (via Git LFS) and a notebook to retrain it. See [`delivery/README.md`](delivery/README.md).
- `jupyter_docker/`, `docker-compose.yml`: the environment the notebooks run in

## run the service

Needs Python 3.12 and [Git LFS](https://git-lfs.com) (for the model file).

```sh
git lfs install
git clone <this repo> && cd <repo>/delivery     # or `git lfs pull` in an existing clone
python -m venv .venv
source .venv/bin/activate                       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn api.main:app --host 127.0.0.1 --port 8000
```

Then open http://127.0.0.1:8000/docs to try the endpoints in the browser. Endpoints and labels are explained in [`delivery/README.md`](delivery/README.md).

## use the Java client

The generated client is in [`delivery/client/java`](delivery/client/java) (Maven, Gradle files included, Java 11+). With the service running:

```java
ApiClient client = new ApiClient();
client.updateBaseUri("http://localhost:8000");
ClassifierApi api = new ClassifierApi(client);
LabelResponse response = api.label(replays);    // List<Replay> → one result per replay, in order
```

More examples and how to regenerate the client: [`delivery/README.md`](delivery/README.md#java-client).

## run the notebooks

The notebooks run in Docker:

```sh
docker compose up --build    # JupyterLab at http://localhost:8888
```

The replay data and hand labels (`data/`) are not in the repo, as they were provided privately by McPlayHD. The service runs without them.
