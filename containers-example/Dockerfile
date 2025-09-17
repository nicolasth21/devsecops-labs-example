# Vulnerable Dockerfile - intentionally insecure for lab purposes
FROM ubuntu:16.04

# Install curl and other packages as root (unsafe practices)
RUN apt-get update && apt-get install -y curl

# Copy a simple script and run it as root
COPY app.sh /app.sh
CMD ["bash", "/app.sh"]
