"""Measure start-up, first-request and warm latency, and memory for each hello-meter image.
Run on the Docker host. Output: one JSON file per image plus a text summary."""
import http.client, json, statistics, subprocess, sys, time, threading

IMAGES = ["hello-python", "hello-java", "hello-dotnet", "hello-node"]
PORT = 18080
RUNS = 5

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout.strip()

def get(conn):
    t = time.perf_counter(); conn.request("GET", "/readings/latest?account=40012345")
    r = conn.getresponse(); body = r.read(); return r.status, (time.perf_counter() - t) * 1000, body

def wait_ready(t0):
    while True:
        try:
            c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=2)
            s, ms, body = get(c); c.close()
            if s == 200: return time.perf_counter() - t0, ms, body
        except OSError:
            pass
        time.sleep(0.01)

def mem(cid):
    return sh("docker", "stats", "--no-stream", "--format", "{{.MemUsage}}", cid).split(" / ")[0]

def load(n, threads=4):
    lat = []; lock = threading.Lock()
    def worker():
        c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=5)
        for _ in range(n // threads):
            s, ms, _ = get(c)
            with lock: lat.append(ms)
        c.close()
    ts = [threading.Thread(target=worker) for _ in range(threads)]
    t0 = time.perf_counter(); [t.start() for t in ts]; [t.join() for t in ts]
    return lat, time.perf_counter() - t0

out = {}
for img in IMAGES:
    res = {"image": img, "starts": [], "first_ms": []}
    for i in range(RUNS):
        t0 = time.perf_counter()
        cid = sh("docker", "run", "-d", "--rm", "--cpus=1", "--memory=512m", "-p", f"{PORT}:8080", img)
        secs, first, body = wait_ready(t0)
        res["starts"].append(round(secs, 3)); res["first_ms"].append(round(first, 1))
        if i == RUNS - 1:
            time.sleep(2)
            res["body"] = body.decode()
            res["mem_idle"] = mem(cid)
            lat, wall = load(4000)
            lat.sort()
            res["warm_p50_ms"] = round(lat[len(lat)//2], 2)
            res["warm_p99_ms"] = round(lat[int(len(lat)*0.99)], 2)
            res["rps"] = round(len(lat) / wall)
            res["mem_loaded"] = mem(cid)
            res["logs"] = sh("docker", "logs", cid) + subprocess.run(["docker","logs",cid],capture_output=True,text=True).stderr
        sh("docker", "stop", "-t", "2", cid)
        time.sleep(1)
    res["start_median"] = statistics.median(res["starts"])
    out[img] = res
    print(json.dumps({k: v for k, v in res.items() if k != "logs"}), flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
