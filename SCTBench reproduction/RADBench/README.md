# RADBench

The RADBench programs were executed for three repetitions with PERIOD. The classification criterion is stated in [../README.md](../README.md). Every matched and roughly matched cell for this group is listed below.

## Matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| RADBench.bug5 | errors | 0 | 0 |

The measured error count agrees with the published report that no bug was found.

## Roughly matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| RADBench.bug2 | schedules (`L`) | 10000 | 8476.7 ± 141.4 |
| RADBench.bug2 | errors | 9 | 8.7 ± 0.6 |
| RADBench.bug3 | schedules (`L`) | 10000 | 10001.3 ± 0.6 |
| RADBench.bug3 | errors | 3478 | 3803.3 ± 13.3 |
| RADBench.bug5 | schedules (`L`) | 10000 | 10001.3 ± 0.6 |
| RADBench.bug6 | schedules | 2950 | 3131.7 ± 12.4 |

## Distinct results

`RADBench.bug6` explores 3131.7 ± 12.4 schedules, near the published total of 2950, and records 0 error interleavings, against the published count of 340.

## Environment

The host and the container used for these measurements are:

| Item | Applies to | Value |
|---|---|---|
| CPU | Host | Intel Core i7-13650HX |
| Logical processors | Host | 20 (14 cores) |
| Memory visible to the experiment | Host, as reported by WSL | about 11 GiB of the host's 24 GiB |
| System and kernel | Host | WSL2, kernel 6.18.58.1-microsoft-standard-WSL2 |
| Docker Engine | Host | 29.1.3 |
| Docker image | Container | `wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc` |
| Operating system | Container | Ubuntu 18.04.5 LTS |
| PERIOD source commit | Container | `b6f72a7b06d01ffa7114b640312873ec2578a5ea` |
| GCC | Container | 7.5.0 |
| Clang | Container | 10.0.0 |
| LLVM | Container | 10.0.0 |
| Python used by `run_PDS.py` | Container | 3.6.9 |
| NumPy used with that Python | Container | 1.19.5 |

The host and container record is in [environment.md](environment.md). The image digest is in [image.md](image.md). Flag meanings for these runs are in [flag_semantics.md](flag_semantics.md). The upstream paths and the modification statement are in [source_metadata.txt](source_metadata.txt).

The shared settings are bug depth 3 (`-d 3`), a configured schedule budget of 10,000 (`-f 10000`), and three repetitions. The per-schedule timeout is 5 seconds except where the table gives another value. Every submitted metrics command in this group records those settings. A recorded schedule total above the configured budget is kept as measured. The workload arguments are:

| Program | Upstream path | Build | Schedule budget | Per-schedule timeout (s) | Arguments |
|---|---|---|---:|---:|---|
| `RADBench.bug2` | `evaluation/RADBench/bug2` | `make` | 10000 | 5 | `LD_LIBRARY_PATH=/workdir/PERIOD/evaluation/RADBench/bug2/src/js/src/Linux_All_DBG.OBJ:/workdir/PERIOD/evaluation/RADBench/bug2/src/nspr-4.6.7/target/dist/lib/ LOOP_UNWINDED_NUM=1 /workdir/PERIOD/evaluation/RADBench/bug2/bin/main` |
| `RADBench.bug3` | `evaluation/RADBench/bug3` | `make` | 10000 | 5 | `LD_LIBRARY_PATH=/workdir/PERIOD/evaluation/RADBench/bug3/src/js/src/Linux_All_DBG.OBJ:/workdir/PERIOD/evaluation/RADBench/bug3/bin/install/lib bin/main` |
| `RADBench.bug5` | `evaluation/RADBench/bug5` | `make` | 10000 | 5 | `LD_LIBRARY_PATH=/workdir/PERIOD/evaluation/RADBench/bug5/src/nspr-4.8.6/target/dist/lib/ bin/main` |
| `RADBench.bug6` | `evaluation/RADBench/bug6` | `make` | 10000 | 5 | `bin/main` |

The build command for every RADBench program is `make`. Several argument lists begin with an `LD_LIBRARY_PATH=...` token, stored as an argument in the manifest and in the metrics commands. `RADBench.bug2` also includes the token `LOOP_UNWINDED_NUM=1`.

## How to rerun this group

These steps follow the image setup in [environment/README.md](../../environment/README.md). They run only this group.


The commands below use this directory by itself. Run the host commands in Ubuntu or in Ubuntu on WSL2. Docker Engine newer than 18.09.7 must be able to start a privileged container.

### Obtain this directory

On the host:

```bash
git clone https://github.com/Liuyuxuan218/PERIOD-reproduction.git
cd PERIOD-reproduction
export REPO="$(pwd)"
export GROUP="${REPO}/SCTBench reproduction/RADBench"
```

### Prepare the environment

On the host, download the pinned image and confirm `SCHED_DEADLINE`:

```bash
docker pull wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc
docker run --rm --privileged wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc \
  chrt -m | grep SCHED_DEADLINE
```

Prepare this group's external data directory and copy its manifest and runner. The runner writes under `/experiment-data/sctbench/RADBench`, which the bind mount exposes from `${SCT_DATA}/sctbench/RADBench`.

```bash
export SCT_DATA="${HOME}/sctbench-data"
mkdir -p "${SCT_DATA}/sctbench/RADBench/scripts"
cp "${GROUP}/manifest.json" "${SCT_DATA}/sctbench/RADBench/manifest.json"
cp "${GROUP}/scripts/run_sctbench.py" "${SCT_DATA}/sctbench/RADBench/scripts/run_sctbench.py"
```

Start the container on the host, if it is not already running:

```bash
docker run -d --privileged --name period-sctbench \
  --mount "type=bind,source=${SCT_DATA},target=/experiment-data" \
  wcventure/period@sha256:8f47d8b9148f2db579627842026e722d0f205ddeab13e70ee41a8df3dbd59fbc \
  sleep infinity
docker exec period-sctbench git -C /workdir/PERIOD rev-parse HEAD
```

The printed commit is `b6f72a7b06d01ffa7114b640312873ec2578a5ea`.

### Reuse completed repetitions

The submitted repetitions are in `"${GROUP}/results/cases"`. Copy them into the external tree before a new suite. `run_sctbench.py` leaves a repetition unchanged when its `metrics.json` already has `"valid": true`, so those runs are not repeated and their files are not overwritten.

```bash
mkdir -p "${SCT_DATA}/sctbench/RADBench/cases"
cp -a "${GROUP}/results/cases/." "${SCT_DATA}/sctbench/RADBench/cases/"
```

An earlier combined suite, if it is still on this machine, is at `${SCT_DATA}/sctbench/cases`. That directory is not the output path of this group's runner.

### Build and run

Inside the container, through `docker exec`:

```bash
docker exec period-sctbench python3 /experiment-data/sctbench/RADBench/scripts/run_sctbench.py \
  /experiment-data/sctbench/RADBench/manifest.json --suite
```

The runner accepts `--suite`. This group's manifest has no pilot program, so `--pilot` is not an entry point. It runs only the programs listed in this directory's manifest. There is no flag that selects a single program. Each program is built with its manifest build command and then run as `run_PDS.py -y -d 3 -f <schedule budget>` plus that program's arguments. New output is written to `${SCT_DATA}/sctbench/RADBench/cases/<program>/repNN/`.

### Collect the records and build the tables

On the host, copy finished external records into this directory. The command copies only programs named in this group's manifest, leaves the source tree in place, and does not replace a destination file whose bytes differ.

```bash
python3 "${GROUP}/scripts/analyze.py" --collect "${SCT_DATA}/sctbench/RADBench/cases"
```

The same command accepts the original combined tree and still copies only this group:

```bash
python3 "${GROUP}/scripts/analyze.py" --collect "${SCT_DATA}/sctbench/cases"
```

Generate this group's tables from the records already stored in `results/cases`. The script locates that directory from its own path, so the current directory does not matter. It writes `results/summary.csv` and `results/per_run.csv` inside this group only.

```bash
python3 "${GROUP}/scripts/analyze.py"
```

To aggregate an external cases directory without copying it, pass that directory. Programs from other groups are ignored, and the external files stay where they are:

```bash
python3 "${GROUP}/scripts/analyze.py" "${SCT_DATA}/sctbench/cases"
```

## Relation to Table 2

The cells above are the matched, roughly matched, and distinct results for this group. The combined comparison is given in [../README.md](../README.md).
