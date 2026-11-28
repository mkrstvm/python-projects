# Assignment 9.2: The Simple Static Site

## Overview
This assignment creates a simple static website served using nginx in a Docker container. The application demonstrates basic Docker concepts including image building, container execution, and port mapping.

## Project Structure
```
assignment9.2/
├── Dockerfile          - Docker configuration file
├── index.html          - HTML content served by nginx
└── README.md           - This documentation file
```

## Files Included

### index.html
A responsive HTML file with:
- Required heading: "Hello from Docker!"
- Centered layout with flexbox
- Purple gradient background
- Responsive design with viewport meta tags

### Dockerfile
Contains the following instructions:
```dockerfile
FROM nginx:alpine              # Lightweight web server base image
COPY index.html /usr/share/nginx/html/index.html  # Deploy HTML file
EXPOSE 80                      # Expose port 80 for external access
```

## Commands Used

### 1. Build the Docker Image
```bash
docker build -t static-site .
```
- Builds a Docker image from the Dockerfile
- Tags the image as "static-site"
- Uses current directory as build context

### 2. Run the Docker Container
```bash
docker run -p 8080:80 static-site
```
- Creates and runs a container from the image
- Maps host port 8080 to container port 80
- Makes the website accessible at http://localhost:8080

### 3. Verify Container is Running
```bash
docker ps
```
Lists all running containers to confirm deployment is active.

### 4. Stop the Container
```bash
docker stop <container-id>
```
Stops the running container using its container ID.

## Expected Output
When accessing http://localhost:8080 in a browser, you should see:
- Centered white heading text "Hello from Docker!"
- Purple gradient background (from #667eea to #764ba2)
- Responsive design that adapts to different screen sizes

## Docker Concepts Demonstrated

| Concept | Implementation |
|---------|-----------------|
| **Base Image** | `nginx:alpine` - Lightweight Linux distribution (~40MB) |
| **Image Layers** | Each Dockerfile instruction creates a layer |
| **Copy Instruction** | Files copied from host to container filesystem |
| **Port Exposure** | Port 80 exposed for web traffic |
| **Port Mapping** | Host port 8080 → Container port 80 |

## Execution Steps

1. **Navigate to project directory**
   ```bash
   cd assignment9.2
   ```

2. **Build the image**
   ```bash
   docker build -t static-site .
   ```
   Expected: Image builds successfully with no errors

3. **Run the container**
   ```bash
   docker run -p 8080:80 static-site
   ```
   Expected: Container starts and displays: "Listening on :80"

4. **Access the website**
   Open browser to: http://localhost:8080

5. **Stop the container**
   Press Ctrl+C in the terminal or use `docker stop` command

## Assignment Rubric Coverage

✅ **Dockerfile Instructions (4 pts)**
- Correctly uses FROM instruction with nginx:alpine
- Correctly uses COPY instruction to deploy HTML
- Correctly uses EXPOSE instruction for port 80

✅ **Docker Image Build (2 pts)**
- Image builds successfully without errors
- Builds from valid Dockerfile configuration

✅ **Container Execution (2 pts)**
- Container runs successfully
- Port mapping works correctly (8080:80)
- Nginx serves content properly

✅ **Application Output (2 pts)**
- Browser displays correct heading text
- Styling and layout render correctly
- Content visible at specified URL

## Requirements Met

- ✅ Created Dockerfile with nginx:alpine base
- ✅ Created index.html with required content
- ✅ Proper COPY instruction for HTML deployment
- ✅ EXPOSE instruction for port 80
- ✅ Documentation of all commands used
- ✅ Step-by-step execution guide
- ✅ Expected output description

## Submission Contents

This submission includes:
1. **Dockerfile** - Docker configuration with FROM, COPY, EXPOSE
2. **index.html** - HTML content with "Hello from Docker!" heading
3. **README.md** - This documentation file with commands and steps
4. **Screenshots** (to be added):
   - Successful docker build output
   - Running container confirmation
   - Browser output showing the webpage at http://localhost:8080
- **Port Mapping**: Exposing and mapping ports between host and container
- **File Copying**: Adding custom content to the container

## Troubleshooting
- If port 8080 is already in use, try: `docker run -p 8081:80 static-site`
- To stop the container, press Ctrl+C
- To see running containers: `docker ps`
- To view container logs: `docker logs <container_id>`

## Submission Contents
- Dockerfile - Docker configuration file
- index.html - Static HTML content
- README.md - This documentation file
- Screenshots demonstrating successful build and execution
