import json, random, statistics, sys, time, zipfile
sys.path.insert(0, r"D:\workspace\GRL 2\delivery")
import os; os.chdir(r"D:\workspace\GRL 2\delivery")

with zipfile.ZipFile(r"D:\workspace\GRL 2\data\validation.zip") as z:
    with z.open("thesis_data_1794427250445.json") as f:
        replays = json.load(f)
print("loaded", len(replays))
random.seed(1)
random.shuffle(replays)

t = time.perf_counter()
from grl import model_store
from grl.classifier import classify, to_model_space
from grl.features import replay_to_row
t_import = time.perf_counter() - t
t = time.perf_counter(); model_store.get_model_bundle(); t_load = time.perf_counter() - t
t = time.perf_counter()
for m in model_store.get_clustering_model(): model_store.get_knn(m)
t_fit = time.perf_counter() - t
print(f"cold start: import {t_import:.2f}s, bundle load {t_load:.2f}s, knn fit all modes {t_fit:.2f}s")

# warmup
classify(replays[:20])

# single replays
single = []
for r in replays[:1000]:
    t = time.perf_counter(); classify([r]); single.append(time.perf_counter() - t)
single.sort()
q = lambda xs, p: xs[int(p * (len(xs) - 1))]
print(f"single (n=1000): median {q(single,.5)*1000:.1f} ms, p90 {q(single,.9)*1000:.1f} ms, p99 {q(single,.99)*1000:.1f} ms, mean {statistics.mean(single)*1000:.1f} ms")

# feature extraction alone per replay
fs = model_store.get_feature_settings()
feat = []
for r in replays[:1000]:
    t = time.perf_counter(); replay_to_row(r, fs); feat.append(time.perf_counter() - t)
feat.sort()
print(f"features only per replay: median {q(feat,.5)*1000:.1f} ms, mean {statistics.mean(feat)*1000:.1f} ms")

# batches
for size in (10, 100, 1000, 5000):
    times = []
    starts = range(0, len(replays) - size + 1, size)
    for s in list(starts)[:5]:
        b = replays[s:s + size]
        t = time.perf_counter(); out = classify(b); times.append(time.perf_counter() - t)
    none = sum(o["cluster"] is None for o in out)
    md = statistics.median(times)
    print(f"batch {size}: median {md:.3f} s over {len(times)} runs -> {md/size*1000:.2f} ms/replay (last batch: {none} not classifiable)")
