# Weather pipeline
API -> Python -> PostgreSQL, run with Docker, tested by GitHub Actions.

    docker compose up --build
    docker compose exec db psql -U postgres -c "SELECT * FROM weather ORDER BY ts DESC LIMIT 5;"

## Next milestones
1. Run it locally, then run it again (no duplicate rows).
2. Push to GitHub and get a green CI check.
3. Add a SQL view with daily average, min and max temperature.
4. Deploy to EC2 and schedule it hourly with cron.
5. Add automatic deployment from GitHub Actions.
