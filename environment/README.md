# PERIOD Reproduction Environment

This document describes how to prepare the PERIOD reproduction environment using Docker, create and manage a named container, verify the software environment, and access the experimental records.

The setup follows the official PERIOD repository and provides additional instructions for WSL2 and Docker Desktop users.


## 1. Requirements

Before installing PERIOD, make sure that your machine satisfies the following requirements.

### 1.1 Hardware Requirements

- A workstation or PC with a multi-core processor.
- Sufficient memory and disk space for Docker images, source code, and experimental data.

Multi-core processors are recommended because PERIOD is a concurrency testing tool.

### 1.2 Operating System Requirements

- Ubuntu 18.04 LTS or later.
- Linux kernel version 4.x or later.
- Windows users can use Ubuntu through WSL2.

### 1.3 Docker Requirements

- Docker version higher than 18.09.7.
- Docker must be installed, running, and accessible from the Ubuntu terminal.

For Linux users installing Docker directly on Ubuntu, Docker can be installed using:

```bash
sudo apt-get update
sudo apt-get install docker.io
```

For Windows users, Docker Desktop with WSL2 integration is recommended.

Official installation resources:

- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Docker Engine Installation on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Desktop WSL2 Backend](https://docs.docker.com/desktop/features/wsl/)
- [Microsoft WSL Installation Guide](https://learn.microsoft.com/en-us/windows/wsl/install)

Windows users should enable WSL2 integration for their Ubuntu distribution in Docker Desktop.

### 1.4 Verify the Host Environment

For Windows users, open PowerShell and check the WSL configuration:

```powershell
wsl --version
wsl -l -v
```

Make sure that the Ubuntu distribution is running under WSL 2.

Then open the WSL Ubuntu terminal and verify Docker:

```bash
docker --version
docker info
```

If Docker is not accessible, check that Docker Desktop is running and WSL2 integration is enabled.

## 2. Clone the Official PERIOD Repository

The original PERIOD source code is maintained at:

https://github.com/wcventure/PERIOD

Clone the official repository in the WSL Ubuntu terminal:

```bash
git clone https://github.com/wcventure/PERIOD.git
```

Enter the source directory:

```bash
cd PERIOD
```

Define the project root automatically:

```bash
export PERIOD_ROOT="$(git rev-parse --show-toplevel)"
```

Verify the source directory:

```bash
echo "$PERIOD_ROOT"
ls "$PERIOD_ROOT"
```

This environment variable is used in subsequent commands to avoid hard-coded user-specific paths.

The source commit used in our reproduction is recorded separately in `period_source_version.txt` in the reproduction repository.


## 3. Install the PERIOD Docker Image

The official PERIOD project provides two ways to prepare the Docker image.

### 3.1 Option A: Pull the Official Pre-built Image (Recommended)

Download the official PERIOD image from Docker Hub:

```bash
docker pull wcventure/period:stable
```

Tag the downloaded image as `period:latest`:

```bash
docker tag wcventure/period:stable period:latest
```

This is the recommended method because the official image already contains the configured PERIOD environment.

### 3.2 Option B: Build the Docker Image from Source

Alternatively, users can build their own Docker image using the Dockerfile provided in the official PERIOD repository.

First, enter the root directory of the cloned repository:

```bash
cd "$PERIOD_ROOT"
```

Build the image:

```bash
docker build -t period:latest --no-cache ./
```

The `--no-cache` option prevents Docker from reusing previously cached build layers.

### 3.3 Verify the Docker Image

After completing either installation method, verify that the image is available:

```bash
docker image inspect period:latest
```

Display the image ID:

```bash
docker image inspect --format '{{.Id}}' period:latest
```

Display the repository digest, if available:

```bash
docker image inspect --format '{{json .RepoDigests}}' period:latest
```

The image should be available locally with the tag `period:latest`.

The two installation methods are alternatives. Only one is required.


## 4. Create and Run the Docker Container

After verifying the Docker image, create a named container using `period:latest`.

### 4.1 Create and Start the Container

Run the following command in the WSL Ubuntu terminal:

```bash
docker run --privileged -it \
  --name period-reproduction \
  period:latest \
  /bin/bash
```

This command:

- Creates a container named `period-reproduction`.
- Uses the verified `period:latest` image.
- Enables privileged mode for the PERIOD environment.
- Opens an interactive Bash shell.

No host directory mount is required.

The container is persistent because the `--rm` option is not used. Experimental files and results stored inside the container remain available when the container is stopped and restarted.

### 4.2 Enter an Existing Container

Check the container status:

```bash
docker ps -a
```

If the container is running, open another Bash session:

```bash
docker exec -it period-reproduction bash
```

If the container is stopped, restart it:

```bash
docker start -ai period-reproduction
```

### 4.3 Exit and Stop the Container

Exit the container:

```bash
exit
```

To stop the container manually from the WSL terminal:

```bash
docker stop period-reproduction
```

The container can be restarted without rebuilding the Docker image.

Important:

- Do not use `--rm` when creating a persistent container.
- Exiting the container does not automatically delete it.
- The container can be stopped and restarted while preserving its writable filesystem.
- Removing the container deletes its writable layer, including files stored only inside it.
- The Docker image remains available even if the container is removed.


## 5. Environment Verification

After entering the Docker container, verify the environment.

### 5.1 Operating System and Kernel

```bash
cat /etc/os-release
uname -a
```

Note that Docker containers share the Linux kernel provided by the host environment.

When using WSL2, the kernel reported by `uname -a` is the WSL2 Linux kernel.

### 5.2 Compiler and Build Tools

```bash
gcc --version
g++ --version
make --version
cmake --version
ld --version
```

### 5.3 LLVM and Clang

```bash
clang --version
llvm-config --version
```

### 5.4 Python and Dependencies

```bash
python --version
pip show wllvm
pip show numpy
```

The recorded environment versions are documented in the following files:

- `host_environment.txt`
- `container_environment.txt`
- `docker_image.txt`

These records distinguish between the host environment and the software environment inside the Docker container.

## 6. Run Experiments

After completing the environment setup and verification, proceed to the experimental reproduction.

Detailed instructions for building and running the DoubleFree benchmark, including the execution procedure and result verification, are provided in the experiment documentation.

Please refer to:

[DoubleFree Experiment Guide](../experiments/doubleFree/README.md)

The experiment guide is the primary reference for the actual DoubleFree reproduction procedure.

## 7. Experiment Documentation

The `experiments/doubleFree/` directory contains the experimental instructions, execution logs, generated error cases, and verification records.

The following table describes the main files and directories:

| File or Directory | Description |
|---|---|
| `README.md` | Instructions for reproducing the DoubleFree experiment |
| `build.log` | Compilation process and build output |
| `run.log` | Recorded experimental execution log |
| `reproduction.log` | Recorded bug reproduction process |
| `replay_check.txt` | Deterministic replay verification records |
| `summary.txt` | Summary of experimental results |
| `SHA256SUMS` | SHA-256 checksums for verifying recorded files |
| `errors/` | Generated error cases identified during testing |
| `*_double-free_replay.log` | Replay logs corresponding to detected double-free cases |

These files provide evidence of the experimental process and support the verification of the reproduced results.

The original experiment records are preserved separately from the environment setup instructions.

## 8. References

- [Official PERIOD Repository](https://github.com/wcventure/PERIOD)
- [Official PERIOD Requirements](https://github.com/wcventure/PERIOD/blob/master/REQUIREMENTS.md)
- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Docker Engine Installation on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Desktop WSL2 Backend](https://docs.docker.com/desktop/features/wsl/)
- [Microsoft WSL Documentation](https://learn.microsoft.com/en-us/windows/wsl/)
