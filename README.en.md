<!-- ALIBODAMA_PROJECT_PREVIEW -->
<div align="center">
  <img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/projects/vodiwalker-panel.svg" width="100%" alt="vodiwalker panel — ALIBODAMA project preview" />
</div>

# VodiWalker Panel

<div align="center">

**Web panel for service, link and subscription management**

[🇮🇷 فارسی](README.md)　|　[🇬🇧 English](README.en.md)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-REST-009688?style=flat-square&logo=fastapi)
![CI](https://github.com/Alibodama/vodiwalker_panel/actions/workflows/ci.yml/badge.svg)

</div>

VodiWalker Panel is a Python/FastAPI application for managing services, links and subscriptions through a web interface. It supports direct Uvicorn execution and Docker deployment.

## Features

- FastAPI web panel
- Link and subscription management
- Optional Telegram bot integration
- Hosting port and public URL configuration
- Configurable runtime data directory
- Browser-based administration interface

## Requirements

- Python 3.11+
- pip
- An available HTTP port

## Local installation

```bash
git clone https://github.com/Alibodama/vodiwalker_panel.git
cd vodiwalker_panel
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`.

## Docker

```bash
docker build -t vodiwalker-panel .
docker run --rm -p 8000:8000 -e PORT=8000 -v vodiwalker-data:/app/data vodiwalker-panel
```

For production, mount a persistent volume and point `DATA_DIR` or `RAILWAY_VOLUME_MOUNT_PATH` to it.

## Environment variables

| Variable | Purpose |
| --- | --- |
| `PORT` | HTTP port; defaults to 8000 |
| `DATA_DIR` | Runtime data directory |
| `RAILWAY_VOLUME_MOUNT_PATH` | Persistent Railway volume path; takes precedence over DATA_DIR |
| `SECRET_KEY` | Stable random secret for sessions/cryptography |
| `TELEGRAM_BOT_TOKEN` | Bot token when Telegram integration is enabled |
| `PUBLIC_BASE_URL` | Public application URL |
| `TCP_PUBLIC_HOST` / `TCP_PUBLIC_PORT` | Optional public TCP connection details |
| `VW_TLS` / `VW_FORCE_PORT` | TLS and generated-config port options |

Use placeholders in documentation and store real credentials only in your hosting provider's environment settings or secret manager.

## Persistence and deployment

The `data/` directory contains runtime state. On hosts with ephemeral filesystems, attach persistent storage before deploying. Verify any external persistence integration in the host configuration before relying on it.

## Quality checks

```bash
python -m compileall -q .
python -m unittest discover -s tests -v
```

GitHub Actions installs dependencies, compiles the Python source and runs the smoke tests on pushes and pull requests.

## Security

- Runtime files under `data/` and local `.env` files are ignored by Git.
- Store real keys and bot tokens in environment variables or a secret manager.
- Use HTTPS for public deployments.
- Replace default administrator credentials and rotate exposed tokens before production use.

## Support

- [GitHub Issues](https://github.com/Alibodama/vodiwalker_panel/issues)
- [Telegram channel](https://t.me/vodiwalkervpn03)

---

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://img.shields.io/badge/ALIBODAMA-Developer%20Portfolio-15243B?style=for-the-badge&logo=github&logoColor=white" alt="ALIBODAMA Developer Portfolio" /></a>
  <br/><br/>
  <a href="https://github.com/Alibodama">GitHub Profile</a> · <a href="https://www.youtube.com/@alibodama">YouTube</a> · <a href="https://t.me/alibodama">Telegram</a>
  <br/>
  <sub>Part of the ALIBODAMA GitHub workspace. Existing project credits, upstream notices, and license terms remain applicable.</sub>
</div>
