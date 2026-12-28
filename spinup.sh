#! /bin/bash
sudo apt update
sudo apt install -y python3-venv python3-pip make
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sudo mv -f fastapi@.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl start fastapi@$(whoami).service
sudo systemctl enable --now fastapi@$(whoami).service