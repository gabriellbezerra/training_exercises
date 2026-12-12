"""
# 2. Backfill January, One Day at a Time
#
# Difficulty: Medium
# Topics: DAG file, catchup, end_date, max_active_runs
#
# Sales figures for January 2026 have to be recomputed day by day.
# Write the DAG sales_backfill:
#
# - One run per day at midnight UTC, for every day from
#   2026-01-01 to 2026-01-31 (the last run is the one for
#   31 January), including days that passed before the DAG
#   was deployed. No runs after January.
#
# - One task, recompute, a BashOperator running:
#   recompute_sales --day {{ ds }}
#   Each run takes about 10 minutes.
#
# - The warehouse cannot take two recomputes at once:
#   runs must go one at a time, each starting when the
#   previous one has finished.
#
# Each scenario deploys your file at a set time and runs
# the scheduler's clock forward.
#
# Graded:
# - The runs that exist.
# - For every task:
#   - State.
#   - Number of tries.
#   - Start and end times.
#   - The command it ran.
#   - What it returned.
#
# 3 hidden scenarios cover the edge cases.
"""

import pendulum
from datetime import timedelta
from airflow.sdk import DAG, dag, task
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.empty import EmptyOperator

with DAG(
    dag_id="sales_backfill",
    schedule="0 0 * 1 *",
    catchup=True,
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    end_date=pendulum.datetime(2026, 1, 31, tz="UTC"),
    max_active_runs=1
):
    recompute = BashOperator(task_id="recompute", bash_command="recompute_sales --day {{ ds }}")
