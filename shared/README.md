# Shared resources

Used across all 8 weeks. Students and teachers both use these.

| Path | Purpose |
|------|---------|
| `docker/docker-compose.base.yml` | Base Postgres + Mosquitto services |
| `docker/.env.example` | Environment variable template — copy to `.env` and edit |
| `scripts/setup_env.sh` | One-time Python venv + dependency setup |
| `scripts/check_postgres.py` | Quick connectivity check before DB weeks |

## Usage

```bash
# First time setup
bash shared/scripts/setup_env.sh

# Start database (weeks 03+)
cd shared/docker
cp .env.example .env
docker-compose -f docker-compose.base.yml up -d

# Check connection
python shared/scripts/check_postgres.py
```
