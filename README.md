# Blackmagic Record

A small command-line tool for sending start and stop recording commands to a Blackmagic camera through its HTTP(S) API.


## Usage

```bash
./blackmagic_record.sh start
./blackmagic_record.sh stop
```

You can also run the commands directly with Python after installation:

```bash
venv/bin/python blackmagic_record.py start
venv/bin/python blackmagic_record.py stop
```

The program reports whether the command was sent successfully or if the request failed. It sends the command to the camera but does not check the resulting recording state.

## Requirements

- Python 3
- `virtualenv`
- A Blackmagic camera reachable over the network, with its control API enabled

### Blackmagic configuration on iPhone

To use it with a camera configured from an iPhone:

1. In the Blackmagic Camera app, configure the iPhone as a remote camera:
   1. Open **Remote Camera Control** and enable it.
   2. Select **iPhone** as the **Remote Camera**. If prompted, you can set a password; this script does not use it.
   3. Open **Network Access**:
      1. Enable **HTTP Server**.
      2. Keep the URL shown; you will need the iPhone's IP address.
2. Verify the setup by opening `https://IPHONE_IP:4444/control/documentation.html` in a browser on the same network. Replace `IPHONE_IP` with the IP address shown in the app. If the API documentation loads, the iPhone is configured.

## Installation

From the project directory, run:

```bash
bash setup.sh
```

The script creates the `venv` virtual environment, installs the dependencies from `requirements.txt`, and makes `blackmagic_record.sh` executable.

## Configuration

Edit the `camera` section in [`config.yaml`](config.yaml):

```yaml
camera:
  ip: "192.168.0.15"
  port: 4444
  verify_ssl: false
  timeout: 5
```

- `ip`: the camera's IP address.
- `port`: the API port (4444 by default in the program).
- `verify_ssl`: verifies the TLS certificate when set to `true`. Use `false` only if the camera uses an untrusted certificate; the connection will not be verified.
- `timeout`: maximum response wait time, in seconds.

The program reads `config.yaml` from the current working directory, so run commands from the project directory. Do not add passwords or other secrets to a version-controlled configuration file.

## API documentation

The [`doc_api/`](doc_api/) directory contains OpenAPI specifications for the Blackmagic control APIs, including transport commands.

---

## Keyboard Maestro

Macros configuration to make the script start and stop with a midi note

### Start

![Keyboard Maestro macro configuration for starting a recording](README_files/KM_Start.png)

### Stop

![Keyboard Maestro macro configuration for stopping a recording](README_files/KM_Stop.png)