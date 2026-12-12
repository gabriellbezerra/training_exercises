"""
# The shop's orders pipeline has three steps, each a shell command.
# Write the DAG orders_daily:
#
# - It runs every day at 06:00 UTC, starting on 2026-01-01.
#
# - Three BashOperator tasks, one after the other:
#   extract runs: extract_orders --date {{ ds }}
#   transform runs: transform_orders --date {{ ds }}
#   load runs: load_orders --date {{ ds }}
#
# - The DAG is deployed after its start date. It must not create
#   runs for the days it missed: only the most recent schedule
#   and the ones after it.
#
# Each test deploys your file at some time and reads the scheduler
# a while later: which runs exist, when each task ran, and the
# command it ran.
#
# Each scenario deploys your file at a set time and runs the
# scheduler's clock forward.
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
    dag_id="orders_daily",
    schedule="0 6 * * *",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
):
    extract = BashOperator(task_id="extract", bash_command="extract_orders --date {{ ds }}")
    transform = BashOperator(task_id="transform", bash_command="transform_orders --date {{ ds }}")
    load = BashOperator(task_id="load", bash_command="load_orders --date {{ ds }}")

extract >> transform >> load
