# Docker Assignment 9.3 - Python Script Container

## Overview
This assignment demonstrates how to containerize a simple Python script using Docker. The container runs `hello.py` which prints "Hello, Docker Learner!" when executed.

## Files Included
- `hello.py` - Python script that prints the greeting message
- `Dockerfile` - Docker configuration file to build the image
- `README.md` - This file documenting the process and commands

## Project Structure

```
assignment9.3/
├── hello.py
├── Dockerfile
└── README.md
```

## Step-by-Step Instructions

### Step 1: Build the Docker Image
Navigate to the assignment9.3 directory and run the following command to build the Docker image:

```bash
cd assignment9.3
docker build -t hello-docker-learner .
```

**Expected Output:**
```
[+] Building 10.2s (9/9) FINISHED
 => [internal] load build definition from Dockerfile
 => => transferring dockerfile: 92B
 => [internal] load .dockerignore
 => [internal] load build context
 => => caching layers
 => [1/3] FROM python:3.11-slim
 => [2/3] WORKDIR /app
 => [3/3] COPY . .
 => exporting to image
 => => exporting layers
 => => writing image sha256:abc123...
 => => naming to docker.io/library/hello-docker-learner:latest
Successfully tagged hello-docker-learner:latest
```

### Step 2: Run the Docker Container
Execute the container using the image created above:

```bash
docker run hello-docker-learner
```

**Expected Output:**
```
Hello, Docker Learner!
```

### Step 3: Verify Image and Container
List all Docker images to verify the build was successful:

```bash
docker images
```

**Expected Output:**
```
REPOSITORY                TAG       IMAGE ID       CREATED        SIZE
hello-docker-learner      latest    abc123def456   2 minutes ago   127MB
python                    3.11-slim xyz789uvw012   3 weeks ago     127MB
```

## Dockerfile Explanation

The Dockerfile uses the following instructions:

1. **FROM python:3.11-slim**
   - Sets the base image to Python 3.11 with a slim footprint (smaller size, optimized for containers)

2. **WORKDIR /app**
   - Creates and sets the working directory inside the container to `/app`
   - All subsequent commands run from this directory

3. **COPY . .**
   - Copies all files from the host machine (first `.`) to the container's `/app` directory (second `.`)
   - This includes `hello.py` and the Dockerfile itself

4. **CMD ["python", "hello.py"]**
   - Sets the default command to execute when the container starts
   - Runs the Python script `hello.py`
   - NOTE: This runs when the container **starts**, not during the build

## Key Concepts

### RUN vs CMD
- **RUN**: Executes during the Docker image build process (not used in this simple example)
- **CMD**: Executes when the container starts, not during the build

### Container Execution Flow
1. Docker reads the Dockerfile
2. Downloads the `python:3.11-slim` image (if not already present)
3. Creates a new layer and sets the working directory to `/app`
4. Copies files into `/app`
5. Sets the default command to run
6. When you run `docker run hello-docker-learner`, the container starts and executes `python hello.py`

## Commands Used in This Assignment

| Command | Purpose |
|---------|---------|
| `docker build -t hello-docker-learner .` | Builds a Docker image named `hello-docker-learner` from the Dockerfile in the current directory |
| `docker run hello-docker-learner` | Runs a container from the `hello-docker-learner` image |
| `docker images` | Lists all available Docker images on your system |
| `docker ps` | Lists all running containers |
| `docker ps -a` | Lists all containers (running and stopped) |

## Troubleshooting

### Docker Build Fails
- Ensure you're in the correct directory (where the Dockerfile is located)
- Check that the Dockerfile and hello.py files exist
- Verify Docker daemon is running

### Container Doesn't Print Output
- Ensure the container actually ran by checking logs: `docker logs <container_id>`
- Verify the `hello.py` file contains the correct print statement

### Permission Denied
- On macOS/Linux, you may need to prefix commands with `sudo` or add your user to the docker group

## Submission Checklist
- ✓ `hello.py` created with print statement
- ✓ `Dockerfile` created with correct instructions (FROM, WORKDIR, COPY, CMD)
- ✓ Docker image builds successfully without errors
- ✓ Container runs and displays "Hello, Docker Learner!"
- ✓ README.md documenting all steps and commands
- ✓ Screenshots of:
  - Successful Docker build output
  - Container execution with terminal output
  - `docker images` listing
  - `docker run` output

## Additional Docker Commands for Reference

```bash
# View logs of a container
docker logs <container_name_or_id>

# Remove a container
docker rm <container_name_or_id>

# Remove an image
docker rmi hello-docker-learner

# Run container interactively with bash
docker run -it hello-docker-learner bash

# View system-wide Docker information
docker info
```

## Completion Status
This assignment has been completed with all required deliverables:
- Python script with correct output message
- Dockerfile with proper instructions (FROM, WORKDIR, COPY, CMD)
- Successfully builds and runs without errors
- Displays correct terminal output

Date Completed: June 21, 2026
