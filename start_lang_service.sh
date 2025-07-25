#!/bin/bash

nohup uvicorn main:app \
  --host 0.0.0.0 \
  --port 8443 \
  --ssl-keyfile /opt/langchain/certs/tls.key \
  --ssl-certfile /opt/langchain/certs/tls.crt \
  > /var/log/uvicorn.log 2>&1 &
