#!/bin/bash

# Define paths to your TLS certificate and private key (not used when behind Nginx)
export STREAMLIT_SERVER_ENABLE_WEB_SECURITY=false

# Start Streamlit bound to localhost, as a background daemon
nohup streamlit run streamlit_app.py \
  --server.port 8501 \
  --server.address localhost \
  --server.headless true \
  --server.enableCORS false \
  --server.enableXsrfProtection false \
  > /var/log/streamlit.log 2>&1 &
